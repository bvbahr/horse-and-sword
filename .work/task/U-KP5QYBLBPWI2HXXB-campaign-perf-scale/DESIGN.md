# Design — Campaign Performance & 5,000-Party Big-Map Scale

## Problem
Owner playtesting on the tiny Vale map (6 settlements, 8 roads, 9 parties) surfaced obvious stuttering even at 1x speed, and the product goal is a large campaign map (200x200 km, 1,000+ settlements, 2,000–5,000+ mobile parties) running smoothly on low-end hardware (`agent1@deb19.lan`, Intel i5-7500 / Intel HD Graphics 630).

Three parallel read-only audits across `core/campaign_world/`, `core/campaign_net/`, `core/campaign_save/`, and `campaign_client/` proved two intertwined root-cause sets:

### 1. Why Tiny Vale Stutters Today Even at 1x Speed
1. **Beat-frequency freeze-and-snap + hard camera lock (`map_view.pmr:24-48`, `transport.pmr:13,694`, `main.pmr:2125-2130`):**
   - Vale's campaign minute is `120 / 1440 = 83.33 ms` (12 Hz = 5 frames @ 60 FPS), while the host broadcasts snapshots at `100 ms` (10 Hz = 6 frames; `116.67 ms` on `campaign-server` due to IEEE-754 `6 * (1/60) < 0.10`).
   - `party_visual_pos` interpolates only the single last minute `[prev_x_km, x_km]` and clamps `frac` at `1.0`. Across every 30-frame (500 ms) cycle at 1x, ~41% of active-march frames have ZERO party motion, followed by 2x–6x snaps when 2 minutes advance in one snapshot. At 6x FF, parties freeze ~71% of frames and teleport at 10 Hz.
   - `follow_party` copies `vpos` directly to `camera.center` with zero smoothing, turning this into full-screen viewport stutter. `heading_rad` also has no interpolation and arrival/stop snaps instantaneously.
2. **10 Hz synchronous full-world encode + UDP loopback + `World.create()`/`NavGrid` rebuild on the render thread (`battle_mode.pmr:128-183`, `campaign_save.pmr:1395`):**
   - Every 100 ms (and on every input command), the render thread runs `csave::encode_world` + `state_digest` + `fnv1a_bytes`, blasts 14–44 UDP chunks over loopback, reassembles byte-by-byte, and calls `csave::decode_world`, which invokes **`cw::World.create(spec)` from scratch 10 times/second** — rebuilding CSR graph, `NavGrid`, `NavPlanner`, `NodeSpatialGrid`, 256 `pow()` calls, CEL rule eval, and `reprice_all_nodes`, before overwriting everything, running `O(H^2)` lot dedup, and hashing the entire world again.
3. **Debug build by default (`mise-tasks/build/campaign` omits `--release`):** quiet `deb19.lan` Vale 1x measured overhead is `startup +80%` (`1,757.6 vs 978.1 ms`), `frame_cpu p99 1.41x` (`4.076 vs 2.897 ms`), and `net_pump p99 2.15x` (`2.912 vs 1.355 ms`); on `gpc21`, `frame_cpu p99` rises `2.67x` (`5.685 vs 2.129 ms`).
4. **GPU/render waste (`world_scene.pmr`, `world_render.pmr`, `world_shaders.pmr`):** no shader warm-up, static landscape & static buildings re-posed/copied/uploaded via `STREAM_DRAW` every frame at `Detail.Full` with zero frustum culling, sky drawn before opaque terrain without early-Z, unused 4x MSAA G-buffer MRT + 2nd resolve despite `outline_strength == 0.0`, heavy unconditional 9-tap PCF + multi-octave terrain noise shader, and un-debounced MSAA FBO recreation on resize.

### 2. Scaling Walls at 200x200 km / 1,000 Settlements / 5,000 Parties
- **Simulation (`core/campaign_world/`):**
  - Hard caps: `MAX_NAV_CELLS = 65536`, `MAX_TRACKS = 256`, 64-hop `route` cap, `MAX_WAYPOINTS = 32`, loader caps (`parties <= 2000`, `people <= 2000`) & linear `load.pmr` ID resolution, `u64` 64-hostile bitmask truncation (`host.pmr:183-213`).
  - `O(P^2 * G)` `recompute_party_cargo_kg` (`holdings.pmr:166`) scanning all 40k+ lots on every party load/unload.
  - Quadratic AI scans (`nav.pmr:1661-1969`) with no party spatial grid and a global raider AABB; missing `dist^2` early-out in `can_party_see_party`; `O(P)` `check_encounters`; 16x redundant cell costs & unbounded node expansions in NavGrid A*; pathological DDA string-pulling (`1.15x` vs `1.282` arable); `O(R)` `party_has_edge_passage` scan per relaxed edge in `route_party_to`; `O(N_oblig)` delivery scan (`sim.pmr:2027`), `O(N_people + W * A)` witness enumeration (`sim.pmr:2319`) & `O(A^2)` `enquire_person`; double-`sqrt` `edge_polyline_point` per minute; `O(Cells * Features * Segs)` `build_nav_grid`; bump-arena leaks in `NavPlanner` heap & `fmt()` event strings.
- **Networking (`core/campaign_net/`, `core/campaign_save/`):**
  - Full-world snapshot is 3.5–8.6 MiB vs `MAX_SNAPSHOT_BYTES = 1 MiB` -> silent drop + infinite 60 Hz encode spin loop + 0 received snapshots; `host.pmr:846` full-world battle-transition preflight wall; `O(H^2)` decode lot dedup (`campaign_save.pmr:960-965`); 128-datagram/frame client drain livelock; `transport.pmr:1191` ACKing reassembly before mirror application; 32 MiB `snap_arena` OOM.
- **3D Client & UI (`campaign_client/`):**
  - `pad_party_slots` (`world_scene.pmr:1604-1627`) pads up to `5,000 * 6 = 30,000` dummy actors at `Detail.Full`; zero frustum culling & zero LOD produces 600k–1.4M blocks (OOMs 32 MiB `frame_arena`!); `WorldTerrain.build` does `O(tex_res^2 * segs)` checks at startup; poor depth ratio at wide zoom (`CAM_NEAR_M = 2.0`, `far_m = 33,264 m` -> ratio `16,632`); `hit_test_*` O(N) & 3x `party_visible_to_seat` per party/frame; 1k+ unculled map plaques; `[N] Reference` / `[J] Ledger` / `Residents` emit thousands of rows hitting `O(K^2)` `seen_ids` in forbidden `client/ui/layout.pmr`.

### Empirical Quiet Baseline (Stage P0 Round-3, `commit 1b0eab19`, `agent1@deb19.lan` & `gpc21`)
Captured on `2026-12-29` from exact commit `1b0eab19907742da0abecb70670aa7ee60a11d12` (`--release` unless noted; full logs on dert shelf `campaign-spike/evidence/perf-p0-baseline-{deb19,gpc21}.log`; prior contended runs archived under `perf-p0-contended-31beaff1-*` and `perf-p0-exploratory-contended-*`).

> **Host provenance:** `deb19.lan` ran under `flock /run/lock/campaign-bench-agent1.lock` after `waitfor` verified **`load_start = 0.29 0.50 1.13 1/313`** (`load1 <= 0.30`) with zero competing CPU or GPU jobs (`top_procs_start` & `top_procs_end` idle; `load_after_stress=0.81` reflects only our single-threaded benchmark process). Exact `commit 1b0eab19` binaries are preserved at `deb19.lan:/home/agent1/scratch/horse-and-sword/campaign-perf/p0-1b0eab19/`. On `gpc21`, RTX 3080 Ti GPU utilization was `0%` before launch, while host CPU load was `28–46` (accounting for elevated `gpc21` CPU/1x p99 jitter; `gpc21` 6x GPU `p50=1.610 / p99=1.665 ms` reflects steady warmed RTX 3080 Ti throughput).

| Benchmark / Metric (`commit 1b0eab19`) | `deb19.lan` (Quiet `load_start=0.29`, i5-7500 / Intel HD 630) | `gpc21` (RTX 3080 Ti, GPU 0%, CPU `load 28–46`) | Pre-declared Target (`STATE.md`) |
|---|---:|---:|---:|
| **`stress-big` (200x200 km, 1k nodes, 2405 curved roads, 5k parties, 10 days, `mode=CHARTER`, bit-identical `sim_digest=3347238479990691800`)** | | | |
| `build_nav_grid_ms` / `build_world_ms` | `40.943 / 90.706 ms` | `55.218 / 111.155 ms` | `nav_grid <= 500 ms` |
| `full_day_ms` (00:00->24:00, non-mutating) p50 / p99 (10 samples) | `2,261.9 / 3,331.2 ms` | `2,230.4 / 3,589.4 ms` | `p99 <= 100.0 ms` (10+ samples) |
| `scheduled_0600_tick_ms` p50 / p99 (10 samples) | `69.19 / 84.58 ms` | `66.10 / 79.09 ms` | — |
| `frame_1x_ms` (24h fresh sweep, 7200f) p99 / max | `3.488 / 73.922 ms` | `3.991 / 76.175 ms` | `p99 <= 0.5 / max <= 4.0 ms` |
| `frame_4x_ms` (24h fresh sweep, 1800f) p99 / max | `4.036 / 73.990 ms` | `4.879 / 76.157 ms` | `p99 <= 1.0 / max <= 4.0 ms` |
| `frame_12x_ms` (24h fresh sweep, 600f) p99 / max | `10.231 / 79.327 ms` | `12.081 / 82.674 ms` | `p99 <= 2.0 / max <= 4.0 ms` |
| Activity (`activity_valid=YES`): carters / replans / flee+pursuit / moving | `15,307 / 110,960 / 20,960 / 3,824` | `15,307 / 110,960 / 20,960 / 3,824` | All positive (`CHARTER`) |
| `tracks_sim` (`1b0eab19` / R4 exact mutation-site): stamped / evicted / `min_evict_age` / `max_per_min` / `max_720m` / `peak_unexpired` | `860,941` / `860,941` / `2 min` / `151` / **`59,771`** / **`59,771`** (`256` cap saturated) | `860,941` / `860,941` / `2 min` / `151` / **`59,771`** / **`59,771`** (bit-identical) | `tracks_evicted_unexpired == 0` |
| `arena_growth_bytes_per_day` (10-day mean) | **`207,169 B/day`** | **`207,169 B/day`** | **`0 B/day`** |
| **`bench-net` (Real Loopback UDP, Symmetric Post-Send Telemetry, `tx_failed=0`)** | | | |
| Vale 1x startup / steady symmetry (`host_tx == client_rx`) | `30 dgram / 28.9 KB`; `602/621,320 B` exact | `30 dgram / 28.9 KB`; `602/621,320 B` exact | Exact symmetry, `tx_failed=0` |
| Vale 1x UDP payload vs IPv6+UDP wire mean / peak (`max_dgram`) | `996.4/1156.3` vs **`1046.7/1214.7 Kbps`** (`1064 B`) | `996.4/1156.3` vs **`1046.7/1214.7 Kbps`** (`1064 B`) | `<= 1500/3000 Kbps` IPv6+UDP, `<= 1232 B` (at 5k!) |
| Vale 1x `host_encode_ms` p99 / `client_decode_ms` p99 | `0.094 / 0.767 ms` | `0.087 / 4.856 ms` | `enc <= 1.0 / apply <= 0.5 ms` (at 5k!) |
| Vale 1x motion frozen / jitter (`speed_ratio=1.000`, `snaps=43/10`) | **`129 / 299`, `6.000x` (OVER)** | **`129 / 299`, `6.000x` (OVER)** | **`0` frozen, `<= 1.5x`** |
| Vale 6x motion frozen / jitter / `step_max` | **`213 / 299`, `INF` (INVALID), `173.21 m`** | **`213 / 299`, `INF` (INVALID), `173.21 m`** | **`0` frozen, `<= 1.5x`** |
| Big 1000x5000 1x initial snap / `snaps_received` (`5s CHARTER`) | **`3,513,617 B > 1 MiB` (`0` recv!)** | **`3,513,617 B > 1 MiB` (`0` recv!)** | `<= 1232 B` payload, full recv |
| Big 1000x5000 1x `host_encode_ms` p99 / `host_step_ms` p99 | `16.413 / 22.616 ms` | `20.362 / 26.889 ms` | `enc p99 <= 1.0 ms` |
| **`campaign --bench` (Vale 1920x1080, 4x MSAA, 2048 shadow, `mode=CHARTER`, `gpu_samples` 100% complete)** | | | |
| Vale 1x Release `startup` (`first_submit` / `first_gpu_done` / `total_usable`) | `9.91 / 58.70 / 978.09 ms` | `11.02 / 22.33 / 5,731.83 ms` | **`total_usable_ms <= 1,500 ms`** (on 1k/5k; `first_gpu_done` diagnostic) |
| Vale 1x Release `frame_cpu_ms` p50 / p99 / max | `0.827 / 2.897 / 3.032 ms` | `0.684 / 2.129 / 2.554 ms` | `deb19 p99 <= 4.0 / max <= 8.0 ms` |
| Vale 1x Release `wall_frame_ms` p50 / p99 (`gpu_wait` p50) | **`47.07 / 49.81 ms`** (`45.84 ms`) | `1.55 / 7.73 ms` (`0.82 ms`) | `deb19 <= 16.67 ms` (60 Hz) |
| Vale 1x Release inclusive `gpu_frame_ms` p50 / p99 (`passes_sum` / `unmeas`) | **`47.093 / 48.282 ms`** (`47.091 / 0.002`) | `1.554 / 7.455 ms` (`1.509 / 0.044`) | `deb19 <= 16.67 ms`, `gpc21 <= 2.0 ms` |
| Vale 6x Release inclusive `gpu_frame_ms` p50 / p99 | **`50.224 / 50.905 ms`** (`120/120`) | `1.610 / 1.665 ms` (`300/300`) | `deb19 <= 16.67 ms`, `gpc21 <= 2.0 ms` |
| Vale 1x Release 7-pass GPU p50 (`shadow/sky/ground/blocks/water/resolve/ui`) | **`0.46 / 2.61 / 28.80 / 9.96 / 0.46 / 4.47 / 0.26 ms`** | `0.08 / 0.15 / 0.73 / 0.33 / 0.01 / 0.21 / 0.01 ms` | Profile-guided cuts in P3 |
| Vale 1x Release `panel=reference:people` (`1,920` rows = `16/f`) `gpu_ui_ms` / `gpu_frame_ms` p50 | **`3.783 ms`** / `54.764 ms` (`120/120`) | `0.116 ms` / `1.811 ms` (`120/120`) | Paginated/virtualized UI in P4 |
| Vale 1x Release `selected_lights_max` (at 07:00 start) / `hover_checks` | **`16`** / `120` | **`16`** / `300` | Gate emitters at midday (`local_light_gain`) |
| Vale 1x Release `motion` & `cam_step` frozen / jitter | **`46 / 119`, `6.000x` (OVER)** | **`124 / 299`, `6.000x` (OVER)** | **`0` frozen, `<= 1.5x`** |
| Vale 6x Release `motion` & `cam_step` frozen / jitter / `step_max` | **`84 / 119`, `INF` (FAIL), `166.71 m`** | **`212 / 299`, `INF` (FAIL), `191.71 m`** | **`0` frozen, `<= 1.5x`** |
| Vale 1x Debug `startup` / `frame_cpu` p99 (`net_pump` p99) | `1,757.59 ms` / `4.076 ms` (`2.912 ms`) | `1,841.12 ms` / `5.685 ms` (`2.871 ms`) | `run:campaign` uses `--release` |

**Key empirical findings from quiet inclusive + 7-pass GPU profiling & track telemetry:**
1. **Intel HD Graphics 630 (`deb19.lan`, quiet `load_start=0.29`, 120/120 samples):** inclusive `gpu_frame_ms = 47.093 ms` (`passes_sum = 47.091 ms`, `unmeasured = 0.002 ms`), with **82% of GPU time in `ground` (`28.80 ms`) + `blocks` (`9.96 ms`)**, `9.5%` in `resolve_post` (`4.47 ms` double 4x MSAA RGBA16F resolve), and `5.5%` in `sky` (`2.61 ms` drawn BEFORE opaque terrain without early-Z). Opening `reference:people` (only 16 rows) adds `+3.52 ms` to `gpu_ui_ms` (`0.26 -> 3.78 ms`) on Intel HD 630, underscoring why P4 pre-layout pagination is critical. At the 07:00 start time all 16 lights are active (`selected_lights_max = 16`); separately, gating emitters during bright midday hours (`local_light_gain` low) eliminates unnecessary fragment light loops. Drawing sky LAST (`GL_LEQUAL`), removing unused `gbuf` MRT + 2nd MSAA resolve when `outline_strength <= 0`, frustum-culling static chunks + tiered dynamic parties, and optimizing `CAMPAIGN_GROUND_FRAG` (4-tap/hardware PCF + distance-gated noise octaves) directly attack the dominant Intel HD 630 passes.
2. **RTX 3080 Ti (`gpc21`, 300/300 samples):** warmed 6x inclusive `gpu_frame_ms = 1.610 / p99 = 1.665 ms` (`water = 0.007 ms` once clocks stabilize; earlier `1.50 ms` observation did not reproduce on warmed 300-frame runs). Note that 1x Release had `p50 = 1.554 ms` / `p99 = 7.455 ms` under disclosed host CPU contention (`load 28–46`); later RTX regression comparisons must use a quiet warmed `gpc21` capture.
3. **Track retention sizing (`tracks_sim`):** under the 256-slot cap, 5,000 parties (`3,824` moving at peak) completely saturate the track ring every ~2 minutes. Round-4 exact mutation-site telemetry (`diag_tracks_stamped`, `diag_tracks_evicted_unexpired`, `diag_min_evict_age_min`, `max_per_min`, `max_rolling_720m`, `peak_concurrent_unexpired`) measures **`tracks_stamped = 860,941`**, **`tracks_evicted_unexpired = 860,941`**, **`min_evict_age_min = 2`**, **`max_per_min = 151`**, **`max_rolling_720m = 59,771`**, and **`peak_concurrent_unexpired = 59,771`** (`sim_digest = 3347238479990691800`, bit-identical to `1b0eab19`; dry TTL = `720 min`, rain multiplier = `0.5` so wet TTL = `360 min`). Because `59,771` is `91.2%` of `65,536` (~9.6% headroom), **`MAX_TRACKS = 65536`** (~4.7 MiB ring buffer) was chosen; Stage P1 confirmed `tracks_evicted_unexpired == 0` over ten days with 5,000 parties.

---

## Approach

### Stage P1 — One simulation for worlds of every size (`core/campaign_world/`, `core/campaign_save/`)
This describes what was built. The first plan of the stage asked for outcomes identical to the old code to the bit; the owner has since said that no old outcome is owed (2026-12-30), so the simpler rule won wherever the two met.

1. **Every marching party is moved every minute.** There is no timing wheel and no second, plainer path for small worlds. What makes a minute cheap is the *armed leg* (`movement.pmr`): when a party is moved from the world's state, the straight stretch ahead of it is noted, and the next minutes walk it by the same sums. A leg may be dropped at any minute without another outcome, so whatever it was armed by has to drop it when it changes: the state of the roads, the party's pace, its orders. A loaded game has none armed. `armed_leg_test.pmr` compares a world that keeps its legs with one that loses them before every minute. Legs earn their place: the mean day at 1000/5000 is 84 ms with them and 454 ms without.
2. **Lists instead of scans.** Parties in the open lie in a grid with a sheet each for raiders, wardens and others (`party_grid.pmr`), tracks and places in grids of their own. The world also keeps who is on the move, who is in which place, who knows what, what comes due and which offers and obligations are open (`indexes.pmr`, `schedules.pmr`), and one table from owner, keeper and good to the lot (`holdings.pmr`). None of it is saved: `rebuild_derived_caches` makes all of it from the state, and the reload tests hold it to that.
3. **Ways over the roads** (`routes.pmr`, `core/graph.pmr`) are the cheapest over the whole graph for what the party carries and may pass, never just the one or two roads by which a seller was found. The search goes by landmarks, whose table is worked out again when the state of the roads changes, and ways that were found are kept until then.
4. **Ways over open land** (`nav_*.pmr`) are searched on a grid of cells, with landmarks worked out once for a land, and then straightened. The line walks through every cell it touches. A search stops at `MAX_NAV_EXPANSIONS` cells; what it has by then is a `Partial` way, which `nav_plan_party_path` does not use (see Harvest).
5. **Mornings in turns** (`trade.pmr`). The places plan their trade in 12 turns from 06:00, one every five minutes. All in one minute made the longest frame of the day.
6. **Limits:** 262,144 cells, 64 waypoints, 256 roads in a way, 65,536 tracks in a ring where the newest takes the place of the oldest. In ten days at 1000/5000 no track goes before its time.
7. **Saves** (`SAVE_VERSION = 4`) hold the heading of the minute before, and lots and encounters are checked for doubles by a table. The checksum is compared before anything in a save is used.
8. **Nothing grows.** The simulation takes 0 B a day from the world's arena; the chronicle is a ring of fixed texts.

---

### Stage P2 — Each seat is told what changed for it (`core/campaign_net/`, `campaign_client/`, `campaign_server/`, `bench/campaign_world/`)

Today the host sends every seat the whole world about ten times a second, private matters and all, and the client makes a new `World` of each. In the big world that is more than the wire takes.

**What was measured first** (`41e708f6`, 1000 settlements, 5000 parties, ten days): the company sees 2 parties on average and 8 at most, and any of 100 other parties as observers 21 at most; tracks 11-15 on average, 76 at most. All seats share one company, so they see the same, and only a little is private to each. The client never writes to its world and runs no simulation on it.

So a seat's share of even the big world is small, and the host can simply work it out anew and compare. The design before this one (stamps at each place that alters the state, tombstones, a ring of events, epochs, generations of visibility, near and far tiers, four channels) answered a load that is not there.

**1. The view (`view.pmr`).** What a seat may know is a set of rows. A row has a kind, a number and its bytes:

| Kind | Which rows a seat has |
|---|---|
| session, sky, counters | one each: speeds, pause, who is connected, who agrees to go faster, who is bargaining; weather and water; the counts the client shows |
| battle, battle spec, invitation | the live battle as `BattleSessionView` has it; the invitation, with its key, only for the session whose token is pinned to that place in the battle |
| road | those that are flooded or closed, or whose toll or load limit is not the pack's |
| place | only the one the company is in: prices, silver, recruits |
| report | the seat's own last-heard reports |
| party | the company and those it sees; stacks, route and waypoints only of the company, and stacks of the other side in an encounter; of the others how many ride and how many of each kind go on foot, which is what is drawn of them |
| person | where those are who are in the company, at its place or lead a party in sight; the purse only of the seat's own person |
| favour | of every person who has any towards the seat's own person |
| office, offer, right, obligation, account, occurrence, pin, chronicle line | what the client shows the seat today: offers of the place it is in, the rights of the company's people (a road is open to all of them), the debts, pins and accounts of its own person alone, and what the residents at its place know of a matter the seat knows too; private terms only where its person knows them |
| lot | the company's, those at its place and those of a pending aftermath |
| track | those the company sees, each with only what it reads from it |
| encounter, aftermath | the open one |

`put_row` writes one row from a world for a seat. A row with nothing to tell is empty, and an empty row is not sent, so the same rule serves for a party out of sight, a road that is open and a place not heard of. What never changes (names, homes, skills, the map) both sides have from the pack.

Which rows a seat has is the host's to choose (`list_rows`), and only the host does. `put_row` only writes a row that is named. Numbers go in as few bytes as they need. A row holds no party's place or heading and not the minute: those change all the time, and motion has them. Lines of the chronicle go by a number that runs on, not by their place in the list, which shifts.

**2. The feed (host, one per seat).** It holds a sorted list per kind of the rows told: number and hash. A patch is made by walking the rows there are now beside those told: a row whose hash differs goes in, a row that is no longer there goes in empty. The first patch of a feed is the same walk against an empty list, so there is no separate baseline, and laying it down first puts the mirror back to nothing known. A patch covers all that changed since the last one, whatever happened in between.

One patch per seat is on its way at a time, and it does not change while it is. The next is made once the client has *laid down* the last one, at most ten a second, or at once after a command or a step of a battle, and for one seat in each step of the host, the one that has waited longest, so that eight seats never fall together and none is left out. A call makes one at once where the host's time stands still (loading, captures). A seat that has not yet shown it hears the host (`token_confirmed`) gets none.

**3. The mirror (client).** One `World` for the session, made from the pack, in which nothing is known: no other party is alive, no place heard of. `lay_patch` writes the rows into it, and an empty row puts back what is there when nothing is known. The derived state the client's rule calls need (lot, right and account indexes, party caches) is brought up to date for the rows that came. No `World.create` and no nav grid after the first. What a party's caches owe to hidden things (cargo, stacks) is sent as the result. A text keeps the room it was first given and is written there again; one that no longer fits gets new room, at least twice the old. So the mirror grows with what a seat learns, as the host's world does, and not with patches. The mirror also lists the tracks seen with how much is read of each, so the client no longer searches for them, and a party is drawn if the mirror has it alive.

**4. The wire (`NET_VERSION = 4`).**
- `S2C_Welcome` names the `feed`, a number the host never gives twice, so that nothing from an older session or an older host is taken in. A client's first nonce is random and it counts up from there. A Hello with the session's token, or from the address of a session not yet confirmed, gets the same Welcome again and begins nothing if its nonce is the one the feed began with, and gets no answer if its nonce is older. Any other Hello is treated as today, and a feed ends with its session. The client answers a Welcome at once with a heartbeat, which stays the message that confirms its token.
- `S2C_PatchPart { host_incarnation, feed, patch, part, parts, payload }`, at most 1200 B with its header.
- `C2S_PatchAck { seat, session_token, feed, patch, first_missing, have: u64 }`, checked like every other message of a seat. `first_missing == parts` says the patch is laid down, and `have` is then its hash: with the count alone one bent bit let the host go on while the client waited for ever. The client says so again whenever a part of a patch it has laid down comes in, so a lost last word does not stop the feed.
- The host sends the missing parts among the 64 from `first_missing`, each again after 0.1 s, then after twice as long each time, but never more than 1 s, until something new is acknowledged. In all no more than 2.5 Mbit/s go to a seat, with 48 B of headers for each datagram and motion counted in; motion never waits for the limit. These waits and the limit run on real time and not on the step's `dt`, which is 0 while a game loads. A client that joins waits as long as new parts keep coming.
- The patch ends in a hash of its number and its bytes. If that is wrong the client asks for all its parts again. If it is right and the patch does not read, the session ends by name: that is a fault, and starting over would hide it.
- `S2C_Motion { host_incarnation, feed, seq, host_s, minute, subtick, speed, parties: [id, x, y, heading] }`, twenty a second, not repeated. With 21 parties it is under 400 B; more than one datagram holds go into a second. It carries the clock too, and shows that the host lives, so `S2C_Keepalive` goes.
- `S2C_SnapChunk`, `C2S_SnapAck`, `S2C_BattleInvite` and `C2S_InviteAck` go, with pinned snapshots, their supersession, the retries of invitations, the size check before a battle and `encode_host_snapshot`. The step of a battle and the invitation are rows, so they come in order and together with the world they belong to. What stays as it is: refusal and leave, commands and their answers, and the save before a battle. The participants' tokens, which today are pinned by the pump of the invitations, are pinned in each step of the host in a battle, so that one who falls out of any phase is known on coming back.

**5. Motion (`motion.pmr`, used by the client and `bench-net`).** A sample is always the plain way between a party's previous place and its present one, by how much of the minute has gone, stamped with the host's clock of real time; that holds for one that has just stopped or arrived too. For that an arrival at the end of a march (the three in `movement.pmr`) leaves the previous place as it was, where today it sets it to the settlement and the last stretch is lost. Every other arrival (entering by order, a covert crossing, one placed by `wandering.pmr`) sets it as today, or the party would be seen to slide there. The client plays the samples back 0.15 s behind the newest, so a lost datagram leaves the way between its neighbours with a frame to spare on each side; after more the party stands until the next. It writes place, heading and clock into the mirror, and nothing else does: all drawing reads `party_pose`, and no row moves a party. Rows are laid down as they come, so a market opens 0.15 s before the company is seen to have ridden the last steps, which it still does. A party new to the mirror is drawn once playback has reached its first sample. It marches if the two samples around it differ. A leap longer than a party can walk is shown as a leap. The playback clock runs with the frame time and is drawn gently towards its mark, and jumps only when it is over half a second off. A new feed empties the samples and sets the clock anew, since a host that starts again counts from 0. The camera that follows the company eases towards it by time and not by frame, before the mouse is looked up.

**6. Around it.** `campaign-server` waits on `core/net/pace` in place of its 4 ms sleep. The release build gets a path of its own (`build:campaign-release`), and `run:campaign` starts that one.

**How it is proved**
- *Same view:* after every patch the mirror gives, for each row the host has told, the bytes the host gives (`put_row` over both, for the host's list of rows), and for all others what a blank mirror gives; over days of play with orders, trades, encounters and floods, in both packs and in made lands, with two seats that know different things.
- *Same picture:* that proof cannot see a field that `put_row` forgets. So all the client shows (each panel and tab, hover card, map overlay and party figure) is made once from the host's world, as today, and once from the mirror, with the places copied over, and has to come out alike.
- *Nothing private:* altering what a seat may not know (a hidden party's place and load, a companion's debts, pins, reports and purse, private terms, a battle key) alters no row of its view and no byte of its motion.
- *A bad link:* over a made link that loses, doubles and reorders datagrams, patches still get through while the state changes without pause, and the mirror is right soon after the last change. The same with a Hello doubled or late, the last acknowledgement lost, eight seats at once, a client that joins again on the same or another address, and a host that starts anew, with things gone in between.
- *Battles:* a client that falls silent and joins again goes on in each phase of a battle; the Stage 6 tests of what a player lives through stay, and those of the old mechanism go with it.
- *Untrusted bytes:* no datagram or patch, whatever its bytes, makes either side panic, and none with a wrong token or feed alters anything.
- *A long campaign:* a seat with 5000 accounts, and one that has heard of all 1000 places, can join and join again.
- *Smoothness:* each step shown is held against the way the party really went on the host between the two samples around it: at most 1.5 times as fast as the fastest it went there, and never nothing if it marched all that time; at 60, 120 and 144 frames a second, at 1x, 4x, 6x and 12x, over changes of speed, stops, arrivals, encounters and a lost datagram. On steady marches the measure is the one in `STATE.md`.
- *Cost:* `bench-net` at 1000/5000 on deb38 with eight seats that have heard of all places and hold 5000 accounts, against the budgets in `STATE.md`, resends included, and nothing grows on either side over a long session. If hashing the accounts anew for each patch is what costs too much, the hash of one is kept until it changes.

### Stage P3 — 3D Terrain, Static Chunk VBOs, M2-Safe Per-Actor Tiered Posing & Profiled GPU Optimization (`campaign_client/world_{geom,scene,render,shaders}.pmr`)

1. **Conservative `WorldTerrain` Acceleration & Camera-Relative Scene-Bounds Depth (`world_geom.pmr`):**
   - Spatially grid road segments, terrain features (expanded by `radius_km` + riverbank margin, preserving original overlap/tie order and inserting long segments into every crossed tile!), and nodes during `WorldTerrain.build`.
   - Spatial bridge grid so `walk_surface_y` is O(1).
   - **Conservative camera-relative `near_m` / `far_m` with ONE consistent scene ceiling (ZERO clipping at both zoom extremes & all map corners!):**
     - Define ONE consistent upper scene ceiling `scene_top_y = terrain.max_y_m + MAX_SCENE_OBJECT_HEIGHT_M` (e.g. `60.0 m`, conservatively bounding the tallest transformed settlement keeps, banners, and lifted actors).
     - Project all 8 corners of the world + scenic-rim + scene-ceiling AABB `[-SCENIC_APRON_M, world_w_m + SCENIC_APRON_M] × [terrain.min_y_m - 10, scene_top_y] × [-SCENIC_APRON_M, world_h_m + SCENIC_APRON_M]` onto the camera forward axis `dot(corner - eye, forward)`.
     - Set `far_m = max(600.0, max_corner_depth * 1.05, dot(target - eye, forward) + 200.0)`: strictly encloses the camera target, every map corner, every hill/tower, and the scenic rim at BOTH `CAM_MIN_DIST_M = 44 m` AND `max_cam_dist_m = 7920 m` (200x200 km) / `792 m` (Vale)!
     - Set `near_m`: when `eye.y > scene_top_y` and all 4 frustum corner rays + bottom-center ray point downward (`ray.y < -0.05`), compute exact minimum forward depth `min_plane_z = min_ray((eye.y - scene_top_y) * dot(ray, forward) / (-ray.y))` to the SAME `y = scene_top_y` ceiling plane, and set `near_m = clamp(min_plane_z * 0.75, 2.0, min(cam.zoom_dist_m * 0.25, far_m * 0.01))`; otherwise `near_m = 2.0`.
     - Verify by unit test across Vale and 200x200 km at min zoom, max zoom, min/max pitch, and all 4 map corners: `near_m > 0`, `near_m < target_depth < far_m`, no visible corner clipped, and crisp 24-bit depth ratio (`~100` at max zoom)!
   - Coarse-to-fine adaptive `raycast_ground_km` (ray-AABB + conservative step bound + binary refinement), validated differentially against the brute-force reference at grazing angles and narrow ridges!
   - Spatially chunked indexed terrain tiles (frustum-culled per frame) + scaled road/biome data texture (`1024`–`2048` for big maps). Compute `CamFrame` once per frame.

2. **M2-Safe Per-Actor Tiered Posing, Transformed Bounds Culling & Static Chunk VBOs (`world_scene.pmr`, `world_render.pmr`):**
   - **Zero edits to forbidden `client/pose.pmr`!**
   - **Transformed final-space culling (fixing flat-space pose mismatch):**
     - Compute every dynamic actor's **final lifted & scaled campaign-world bounding sphere** `(world_x, ground_y + center_y * scale, world_z, radius * scale)` FIRST in `world_scene.pmr`.
     - Test that final bounding sphere against **BOTH** the camera frustum (main visibility) **AND** the directional sun shadow frustum (shadow-caster visibility).
     - Pass **`frame = none`** to `pose::pose` (so `pose::pose` NEVER applies an unadjusted flat-space frustum cull that could discard a lifted/scaled actor!), while computing the virtual LOD eye from **actor-relative scaled eye offset** (`actor_flat_pos + (cam_eye - actor_lifted_pos) / PARTY_SCALE`) so `Detail.Tiered` evaluates the true angular size from the actor's lifted position!
   - **Kill `pad_party_slots` cleanly with full surface-preserving identity re-stamping:**
     - Pose each visible/shadow-casting dynamic actor **one at a time** (1-element slice `[actor.view]`) via `pose::pose(rig, single_view, none, scaled_eye, pose::Detail.Tiered, &flat, time_s + stable_phase_s, ..., frame = none)`:
       - Consumes the EXACT `posed.blocks` and `posed.emitters` returned for that actor (exact accounting for `Detail.Tiered`, mixed tiers, and reordered batches!).
       - Because `index == 0` for every single-actor call, an actor's pose NEVER shifts when unrelated parties enter/leave view!
       - Inside the existing per-block transform loop (`world_scene.pmr:580-615`), compute `stable_hash = faces::mix_agent_hash(actor.view.agent)` and re-stamp `inst.colour` (top tint byte) and `inst.meta` strictly following `client/pose.pmr:1007-1054` (`Marks.of` + `BodyMarks`): preserving the original `surface` code (`bits 0..4`), `stain` bits (`bits 5..7`), `seed_byte` (`bits 8..15`), `Surface.Standard` `banner_byte`/`sign` intact, `side_byte` fallback whenever a body's `face_pool`/`coat_pool` is empty, per-body pool selection for `Face`/`Hair`/`Horse`, window seeds on buildings, `part_id` offset (`bits 24..31`), and `emit.id`.
     - Beyond far zoom/distance, emit ultra-compact 2–4 block heraldic pennants/markers instead of full riders.
     - Prove via automated unit + visual tests that an unchanged party's exact `pose::Instance` blocks (including banner, face, horse coat, stain, tint, and transform) do not change when unrelated parties enter/leave view!
   - **Spatial Static Chunks (`STATIC_DRAW` VBO):** bake static landscape props AND static settlement buildings (2-tier close/far static chunks; window glow & wind sway are GPU-animated!) ONCE at load into a 2D chunk grid inside ONE shared `STATIC_DRAW` instance VBO. Each frame, frustum-cull chunks for main pass AND cull against the **shadow orthographic frustum** (so off-screen shadow casters still cast visible shadows into view!) — zero static CPU copy, zero static re-posing, zero static PCIe upload per frame!

3. **Data-Driven GPU & Intel HD 630 Optimization (`world_render.pmr`, `world_shaders.pmr`):**
   - **Profile first (P0 inclusive `GL_TIMESTAMP` + 7-pass breakdown):** directly target the measured Intel HD 630 (`ground`, `blocks`, `resolve_post`, `sky`) and RTX 3080 Ti (`water`, `ground`) bottlenecks:
   - Draw sky **LAST** at far depth (`z = 1.0`, `GL_LEQUAL`, depth write off) after opaque terrain + blocks so early-Z rejects ~85–90% of sky pixels (100% visually identical!).
   - Skip `gbuf` MRT attachment write, `glColorMaski(1, ...)`, and second MSAA `glBlitFramebuffer` when `preset.outline_strength <= 0.001` (verifying `POST_FRAG` gbuf reads and FBO completeness in both paths, AND isolating its exact effect on RTX `gpu_water_ms` by A/B measurement!).
   - Gate emitter brightness with `frame_atmo.local_light_gain` / dusk threshold so `selected_lights == 0` during bright midday hours, AND spatially cull emitters to camera bounds before `atmosphere::select_lights`.
   - Test & validate `CAMPAIGN_GROUND_FRAG` cuts independently on Intel HD 630 (distance-gated high-frequency noise octaves, rotated 4-tap / hardware `sampler2DShadow` PCF, tightened visible-frustum shadow coverage) — keeping the exact `gritty_lowfi` aesthetic intact (any MSAA/shadow quality trade-off requires owner sign-off via dert!).
   - Warm up shaders in `WorldRenderer.open`, add 100 ms debounced resize, `gl::flush()`, and minimized-window sleep.

---

### Stage P4 — UI Overlays, Spatial Hit-Testing & Modal Virtualization (`campaign_client/{map_view,panels,main}.pmr`)
Zero edits to forbidden `client/ui/{layout,draw}.pmr`!
1. **Single visibility pass & O(1) indexed hit-testing:** compute visible on-screen settlements, parties, tracks, and crossings once per frame via spatial grid camera AABB queries; reuse for 3D scene synthesis, plaques, AND hover/click hit-testing (preserving exact nearest-hit, priority, and unlabelled-entity selection!).
2. **Zoom-aware decluttered plaque budget:** prioritize player party, hovered/selected, active encounter/target, major/nearby settlements, closest visible hostiles; screen-space occupancy grid drops overlapping low-priority plaques cleanly (`<= 64–96` plaques) while keeping unlabelled entities selectable.
3. **Pagination / virtualization BEFORE formatting & nested scans in `panels.pmr`:** paginate EVERY large section in `[N] Reference` (`Settlements`, `People`, `Roads`, `Offices`), `[H] Help` (`Goods` auto-table), `[J] Ledger` (`Treasury`, `Accounts`, `Obligations`, `Pins`, `Rights`), and Settlement (`Overview`, `Market`, `Recruit`, `Residents`, `Offers`, `Crossings`) to ~25 rows/page BEFORE formatting strings, running per-row office/account lookups, or emitting UI boxes, plus per-node resident index and O(1) account dedup. Verify via `--bench-panel <modal:section>` (using `--bench-seed-ledger` where a pack starts without player ledger records) across every large section confirming section-specific `target_section_rows_emitted > 0` + dense-cluster, label-overlap, page-change, disappearing-row, and stale-click unit tests!

## Alternatives considered
1. **Running loopback `CampaignServerNet` on a background thread:** Rejected (`L-YIIHWFQG5A7WSGL2`: Pomar spawned threads cannot call `#alloc`). Keeping loopback in-process with `< 0.05 ms` (Vale) / `< 1.0 ms` (5k) delta encode/apply preserves identical solo/co-op UDP architecture (`D-Y2CTB5SOQUWWXMAL`) and clean battle switching.
2. **Compressed full-world snapshots:** Rejected; still megabytes each time, all of it decoded, and private matters reach every seat.
   **Stamps of change at each place that alters the state, with tombstones, a ring of events, epochs and four channels** (the design of Stage P2 until 2026-12-30): Rejected before it was built. It saves working out a view that costs little, and one forgotten stamp is a client that is wrong without anybody seeing it.
   **A party's course sent once and played on by the client:** Rejected. It saves little of what is a small datagram, and the client would have to know all that turns or slows a party.
3. **Sending a carter by the one or two roads over which its seller was found:** Rejected. The seller is chosen by what the goods cost on arrival, and a way over three or more roads can be cheaper for the party that goes there.
4. **A timing wheel that moves parties only when something about them changes:** Built, then removed (owner, 2026-12-30). It saved about 22 ms of a simulated day and nothing visible in a frame, every reader of a position had to know of it, and it made other decisions than the plain steps.
5. **Editing protected `client/pose.pmr` or `client/ui/layout.pmr`:** Rejected (forbidden M2 files). Transformed bounds culling + per-actor `pose::pose(..., frame = none)` + full `Instance` re-stamping in `world_scene.pmr` and pre-layout pagination in `panels.pmr` solve both cleanly inside campaign-owned files.

## Risks & open questions
- **Intel HD 630 1080p headroom at 4x MSAA:** Once the quiet inclusive GPU breakdown is captured in P0, if 1080p 4x MSAA + 2048 shadows on Intel HD 630 still exceeds `16.67 ms` even after skipping G-buffer MRT, drawing sky last, zero midday point lights, and lossless shader tightening, we will surface a concise options sheet on dert (never silently lowering quality preset without owner sign-off!).
- **5,000-party pack export parity:** Until Stage P1 lifts loader caps, `export-big-pack` clamps to pre-P1 limits and is explicitly classified as a pre-P1 workload; immediately after Stage P1, `export-big-pack` exports a genuine 1,000-settlement / 5,000-party pack with a real production-loader content digest for Stage P3/P4 client benchmarks.
