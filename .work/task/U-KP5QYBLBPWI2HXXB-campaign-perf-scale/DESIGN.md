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
| place | only the one the company is in: prices, the silver and the stock that are free, recruits |
| report | the seat's own last-heard reports |
| party | the company and those it sees; stacks, order, route and waypoints only of the company, and stacks of the other side in an encounter; of the others what the client shows: men, wounded, posture, load, speed, disorder, the road they are on and which way, how many ride and how many of each kind go on foot. What they are ordered to do is not told |
| person | who is with the company and who lives at its place; the purse and the goods only of the seat's own person. Who leads a party in sight is in the pack |
| favour | of every person who has any towards the seat's own person, and towards nobody else |
| office | those that are not as the pack has them |
| offer, right, obligation, pin, chronicle line | what the client shows the seat today: offers of the place it is in, the rights of the company's people (a road is open to all of them), the debts and pins of its own person alone, the newest 50 lines that are for all or for it |
| track | those the company sees, each with only what it reads from it |
| encounter, aftermath | the open one, which the mirror always has as its first; the other side of it is told wherever it is; what is left to take |
| occurrence | those the seat's person has an account of: who did it only if it was they themselves, what was done only if they know and do not just suspect, private terms only where they know them |
| account | those of the seat's own person; and of who holds an office at the place, that they know of a matter the seat knows too, told as if it were by the occurrence from which the seat has it |

`put_row` writes one row from a world for a seat. A row with nothing to tell is empty, and an empty row is not sent, so the same rule serves for a party out of sight, a road that is open and a place not heard of. What never changes (names, homes, skills, the map) both sides have from the pack.

Which rows a seat has is the host's to choose (`list_current`, `list_learned`), and only the host does. `put_row` only writes a row that is named. Numbers go in as few bytes as they need. A row holds no party's place or heading and not the minute: those change all the time, and motion has them. Lines of the chronicle go by a number that runs on, not by their place in the list, which shifts.

**2. The feed (host, one per seat).** It holds the rows told, by kind and number, with their bytes. A patch is made by walking the rows there are now beside those told: a row whose bytes differ goes in, a row that is no longer there goes in empty. The first patch of a feed is the same walk against an empty list, so there is no separate baseline, and laying it down first puts the mirror back to nothing known. A patch covers all that changed since the last one, whatever happened in between. It is a flag, whether to begin from nothing, and then for each row how far its key is from the one before, its length and its bytes.

The rows are kept and not hashed, 0.3 MB for a seat after a long campaign: to write and compare all of them took 0.8 ms on deb38, where sorting its accounts, writing and hashing took 1.8 ms. Occurrences and accounts, nearly all of that, are written anew only when the seat's person, or an officer at its place, has learned something, which the world counts for each person (`person_account_news`).

One patch per seat is on its way at a time, and it does not change while it is. The next is made once the client has *laid down* the last one, at most ten a second, or at once after a command or a step of a battle, and for one seat in each step of the host, the one that has waited longest, so that eight seats never fall together and none is left out. A call makes one at once where the host's time stands still (loading, captures). A seat that has not yet shown it hears the host (`token_confirmed`) gets none.

**3. The mirror (client).** One `World` for the session, made from the pack, in which nothing is known: no other party is alive, no place heard of. `lay_patch` writes the rows into it, and an empty row puts back what is there when nothing is known. The derived state the client's rule calls need (lot, right and account indexes, party caches) is brought up to date for the rows that came. No `World.create` and no nav grid after the first. What a party's caches owe to hidden things (cargo, stacks) is sent as the result. The texts of rows lie in an arena of their own, which is emptied when the mirror begins from nothing. A text that is told anew takes new room, so the arena grows with what a seat learns; a patch for which its 64 MB do not suffice is refused, and then the client asks for a feed from nothing. The mirror also lists the tracks seen with how much is read of each, so the client no longer searches for them, and a party is drawn if the mirror has it alive.

**4. The wire (`NET_VERSION = 4`).**
- Every datagram, either way, ends in a hash of its bytes (`seal`, 8 B, so 1208 B at most), and one that does not fit its hash is thrown away unread (`unseal`), as if it had been lost. The checksum of UDP is weak and may be missing, and without the hash one bent bit in a sample froze the map, and one in a command left a seat deaf. The hash is no secret and keeps nobody out; what a hostile sender could do is stopped by the token and the checks below.
- The host carries out only the command whose number comes next. A client sends its first unanswered one until it is answered, so an honest one leaves out none, and nobody can use up the numbers of a seat for the player after them. A session that begins anew also gets none of the answers to the one before.
- `S2C_Welcome` names the `feed`, a number the host never gives twice, so that nothing from an older session or an older host is taken in. A client's first nonce is random and it counts up from there. A Hello with the session's token, or from the address of a session not yet confirmed, gets the same Welcome again and begins nothing if its nonce is the one the feed began with, and gets no answer if its nonce is older. Any other Hello is treated as today, and a feed ends with its session. The client answers a Welcome at once with a heartbeat, which stays the message that confirms its token.
- `S2C_PatchPart { host_incarnation, feed, patch, part, parts, payload }`, at most 1200 B with its header.
- `C2S_PatchAck { seat, session_token, feed, patch, first_missing, have: u64 }`, checked like every other message of a seat. `first_missing == parts` says the patch is laid down, and `have` is then its hash: with the count alone one bent bit let the host go on while the client waited for ever. The client says so again whenever a part of a patch it has laid down comes in, so a lost last word does not stop the feed.
- The host sends the missing parts among the 64 from `first_missing`, each again after 0.1 s, then after twice as long each time, but never more than 1 s, until something new is acknowledged. In all no more than 2.5 Mbit/s go to a seat, with 48 B of headers for each datagram and motion counted in; motion never waits for the limit. These waits and the limit run on real time and not on the step's `dt`, which is 0 while a game loads. A client that joins waits as long as new parts keep coming.
- The patch ends in a hash of its number and its bytes. If that is wrong the client asks for all its parts again. If it is right and the patch does not read, the session ends by name: that is a fault, and starting over would hide it.
- `S2C_Motion { host_incarnation, feed, seq, host_s, minute, subtick, speed, part, parts, parties: [id, x, y, heading] }`, twenty a second, not repeated. With 21 parties it is under 400 B; more than one datagram holds go into a second. It carries the clock too, and shows that the host lives, so `S2C_Keepalive` goes.
- `S2C_SnapChunk`, `C2S_SnapAck`, `S2C_BattleInvite` and `C2S_InviteAck` go, with pinned snapshots, their supersession, the retries of invitations, the size check before a battle and `encode_host_snapshot`. The step of a battle and the invitation are rows, so they come in order and together with the world they belong to. What stays as it is: refusal and leave, commands and their answers, and the save before a battle. The participants' tokens, which today are pinned by the pump of the invitations, are pinned in each step of the host in a battle, so that one who falls out of any phase is known on coming back.

**5. Motion (`motion.pmr`, used by the client and `bench-net`).** A sample is always the plain way between a party's previous place and its present one, by how much of the minute has gone, stamped with the host's clock of real time; that holds for one that has just stopped or arrived too. For that an arrival at the end of a march (the three in `movement.pmr`) leaves the previous place as it was, where today it sets it to the settlement and the last stretch is lost. Every other arrival (entering by order, a covert crossing, one placed by `wandering.pmr`) sets it as today, or the party would be seen to slide there. The client plays the samples back 0.15 s behind the newest, so a lost datagram leaves the way between its neighbours with a frame to spare on each side; after more the party stands until the next. It writes place, heading and clock into the mirror, and nothing else does: all drawing reads `party_pose`, and no row moves a party. Rows are laid down as they come, so a market opens 0.15 s before the company is seen to have ridden the last steps, which it still does. A party new to the mirror is drawn once playback has reached its first sample. It marches if the two samples around it differ. A leap longer than a party can walk is shown as a leap. The playback clock runs with the frame time and is drawn gently towards its mark, and jumps only when it is over half a second off. A new feed empties the samples and sets the clock anew, since a host that starts again counts from 0. The camera that follows the company eases towards it by time and not by frame, before the mouse is looked up.

**6. Around it.** `campaign-server` waits on `core/net/pace` in place of its 4 ms sleep. The release build gets a path of its own (`build:campaign-release`), and `run:campaign` starts that one.

**How it is proved**
- *Same view:* after every patch the mirror gives, for each row the host has told, the bytes the host gives (`put_row` over both, for the host's list of rows), and for all others what a blank mirror gives; over days of play with orders, trades, encounters and floods, in both packs, with two seats that know different things.
- *Same picture:* that proof cannot see a field that `put_row` forgets. So all the client shows (each panel and tab, hover card, map overlay and party figure) is made once from the host's world, as today, and once from the mirror, with the places copied over, and has to come out alike.
- *Nothing private:* altering what a seat may not know (a hidden party's place and load, a companion's debts, pins, reports and purse, private terms, a battle key) alters no row of its view and no byte of its motion.
- *A bad link:* over a made link that loses, doubles, reorders and bends datagrams, patches still get through while the state changes without pause, and the mirror is right soon after the last change. The same with a Hello doubled or late, the last acknowledgement lost, eight seats at once, a client that joins again on the same or another address, and a host that starts anew, with things gone in between.
- *Battles:* a client that falls silent and joins again goes on in each phase of a battle; the Stage 6 tests of what a player lives through stay, and those of the old mechanism go with it.
- *Untrusted bytes:* no datagram or patch, whatever its bytes, makes either side panic, and none with a wrong token or feed alters anything.
- *A long campaign:* a seat with 5000 accounts, and one that has heard of all 1000 places, can join and join again.
- *Smoothness:* each step shown is held against the way the party really went on the host between the two samples around it: at most 1.5 times as fast as the fastest it went there, and never nothing if it marched all that time; at 60, 120 and 144 frames a second, at 1x, 4x, 6x and 12x, over changes of speed, stops, arrivals, encounters and a lost datagram. On steady marches the measure is the one in `STATE.md`.
- *Cost:* `bench-net` at 1000/5000 on deb38 with eight seats that have heard of all places and hold 5000 accounts, against the budgets in `STATE.md`, resends included, and in the second half of a phase neither side may take more than 16 KB of new room. `bench-view` measures the making and the laying down alone.

### Stage P3 — The land in squares, blocks only where they are seen, and a frame the Intel card can draw

Rewritten on 2026-12-30 from measurements; `campaign_client/` and its shaders only. Not to be edited: `client/{pose,idle,banners}.pmr`, `client/ui/{layout,draw}.pmr`. `panels.pmr`, `core/campaign_net/{rows,view}.pmr` belong to P4 and to `campaign-skills`.

**What is wrong today**

- *The big map cannot be shown.* On 1,000 settlements and 5,000 parties the client starts for minutes (every texel and every height asks every road piece, feature and settlement), then stops in its first frame: `campaign_frame is full` (24 MB for the blocks of all settlements, posed in one frame). Had it drawn, a texel of the one 512² picture of all roads would be 9.6 m, and 560 trees would stand on 4.8 km.
- *Vale at 1080p takes 46 ms on the Intel HD 630; 16.67 are allowed.* A throwaway client with switches says where they go (`gpu_*_ms` p50, 40 frames, deb19 with nobody else on its GPU; base runs before, between and after agree within 2 %):

| drawn with | ground | blocks | sky | resolve, post | frame |
|---|---|---|---|---|---|
| as it is | 28.6 | 9.3 | 2.6 | 4.5 | 46.3 |
| half as many cells each way in the ground's mesh | 19.9 | 9.4 | 2.6 | 3.9 | 36.9 |
| the still half of the ground's colour from a picture | 13.7 | 9.3 | 2.6 | 4.5 | 31.4 |
| no lamps (24 are lit at the bench's hour, by day too) | 18.1 | 7.6 | 2.6 | 4.5 | 33.9 |
| blocks' depth first | 28.7 | 5.4 | 2.6 | 4.5 | 42.5 |
| no second colour target | 28.4 | 7.4 | 2.5 | 3.0 | 42.5 |
| sky last | 28.7 | 9.4 | 1.1 | 4.4 | 45.0 |
| all of these but the lamps | 8.5 | 4.5 | 0.7 | 2.6 | 17.6 |
| all of these | 3.6 | 3.6 | 0.7 | 2.6 | 11.6 |

  Not worth having: `R11G11B10F` colour (slower), 2x or no MSAA (about 2.5 ms, and it shows), one shadow tap instead of nine (about 1 ms).

**1. The land as a function of the place (`campaign_client/land.pmr`, new; takes the heights and masks out of `world_geom.pmr`)**

- `Land.build` puts road pieces, river pieces, the discs of features, terraces, shallow fords and bridges into cells of 48 m, each into every cell that it can have a say in, in the order of the map, since overlapping terraces depend on it. The height that all settlements together give the land (a mean over all of them) is worked out once on a lattice of 24 m and read off with a cubic. No table of heights and no texture of the whole map is left.
- `height_exact(land, x, z, cell_m)` has today's formulas. Where rivers meet, the one that cuts deepest there decides: when it was the nearest, the ground had a step of some metres halfway between a brook and a wide river. A river's bed is carved only where the cell is narrower than 1.7 of the river's half width; further out the ground simply covers the water, and the river is painted on it (part 3).
- *One noise for both sides.* Today the processor and the shader each have a `hash21` of their own, and the shader's falls apart far from the origin: at 2,400 m, 60 % of the pebbles equal their neighbour. Both get the same noise over whole numbers (`uvec2`), so that a painted bank lies where the height has it, and a wood where its trees stand. The shapes of the hills change a little by it.
- `height_at` is what everybody stands on: the two flat triangles that are drawn between the corners of a lattice of 3 m over the whole land. A corner comes out of the square that holds it, or is worked out; the answer is the same either way, so nothing jumps when a square is made. The heights of settlements, portals and bridges are worked out once, since the map asks for all of them in every frame.
- Road, bank and biome weights at a point, for placing things. Bridges, terraces, portals and the ground of a standoff are asked through the cells.
- The mouse's ray is followed only between the land's highest and lowest height, in steps that grow with the distance, then halved.

**2. Squares (`campaign_client/squares.pmr`, new: which squares, their slots and their meshes)**

- The finest square is 96 m: 33 × 33 corners, 3 m apart, and a picture of 256² texels, 0.375 m each (a texel of today's roads in Vale is 1.125 m). Each level is twice as large with as many corners and texels.
- A square is drawn as four of the next level once the eye is nearer than 2.5 of its sides, and stays so until the eye is further than 2.75. A texel is then at most about 2.5 pixels at 1080p where the level changes; the smallest things that the still ground shows are 2.3 m.
- *A quarter that is not ready yet is drawn out of the larger square*, whose list of indices is laid out by quarters for this, each with skirts of its own. A skirt is drawn only on a side beyond which the same corners are not drawn, and hangs down to one floor below all ground, so no depth has to be worked out for it. So there is never a hole, nothing is drawn twice, and what was already fine stays fine.
- All squares are drawn with all their corners, only the finest ones further than 320 m with every second one. The cells are then 3 m up to 320 m, 6 m up to 960 m, and grow from there with the distance. From where Vale opens that is the mesh that the probe measured. With 6 m from 160 m on, one place in twenty on Vale's roads would be more than two pixels off, and with coarser cells further out the drawn ground would part from `height_at` by 3 m at 480 m, and parties would float.
- Counted for random cameras: 18 squares in Vale and 23 on the big map in the usual view; in Vale 34,000 triangles in the usual view and 83,000 in the 99th percentile, where today it is 100,000 always.
- Squares are made for a view a tenth wider than what is seen. There are 160 slots, the one unseen for longest given up first. A 16:9 window was counted to need at most 149, a 32:9 one up to 205, which happens in one view of fifty: if no slot is free, the larger square is drawn. The coarsest squares cover all the land, are made at the start and stay.
- What is in view is made before the first frame; after that, in each frame, as many squares as are begun within 1 ms, at least one: those in the picture before those beside it, and of them the coarsest first, then the nearest. A square costs the processor 37 × 37 heights, two rows more on each side: one for the slopes at its edge, one for those beside it, to which its picture reaches. How many are painted in a frame is not limited any further: the flight over Vale keeps within its share of the frame with it, and a limit would leave the ground coarse for longer after a fast climb.
- A river's water is one ribbon for the whole map, as today, at its true height.

**3. A square's picture, painted once by the GPU**

1. The road and river pieces that reach it, as quads, the greater value kept (`MAX` blending): road, paving, covert way, and in the fourth channel the bank up to a half and above that the river itself, where its bed is not carved. All pieces lie in one buffer that never changes, in the order of the cells, so a square draws one range for each row of cells and nothing is gathered. A way is never thinner than one texel, and is the fainter the more it had to be widened, or the far view of the big map would be a quarter road.
2. The discs of features and settlements likewise: arable, woodland, highland, yard.
3. One triangle over the whole picture, which reads heights and slopes from a small picture of the square's corners, with the still half of today's ground shader, into two RGBA8 layers: the root of the colour and how much is bare soil; the bump, the ruts and the covert way. What today fades with distance (45 to 320 m) fades with the square's level; the fade over the hills (80 to 760 m) stays in the frame's shader.
4. Three halvings of both. The picture reaches four texels over the edge on each side (264² in all), so that neighbours agree when they are halved too.

Simplified by this, and for the owner to judge on the sheet: road, yard and scree get wet alike; the wet bank loses its own fine noise; covert ways and banks are darkened by wetness like the rest; scree follows the slope between corners, so it can change a little with the level.

What stays in each frame's shader: two fetches, the grass and pebbles of the last 130 m, wetness and puddles, the water's edge, the light on covert ways, sun, shadow, lamps, fog. Each square is told only of the lamps that reach it, all of them, and the vertex shader lists them again for each triangle. The noise of grass and pebbles comes from a picture of 256² that holds the four numbers around each whole place; it repeats after 34 m at the finest, and is seen within 130 m.

**4. Blocks only where they are seen (`world_scene.pmr`)**

- *Trees and boulders* stand on today's grid of 15.5 m with today's rules and seeds, over all the land, neither stretched nor cut at 560. They are placed and posed once for each group of 4 × 4 cells that comes near, within the same 1 ms as the squares and after them, the nearest first; until then a group is not drawn. Those in view are made before the first frame. The store holds 1,536 groups (875 were counted in view at most at 16:9, 1,354 at 32:9), the one unseen for longest goes first. Nearer than 800 m all their blocks are drawn, up to 2,400 m only the few large ones, further away none.
- *Settlements:* an actor whose blocks are the same at two different times is still. The still blocks of all settlements are made once at the start, as today in one batch, the largest first within each settlement (35 ms and 24 MB for 1,000). A far settlement draws only those that are larger than 1.5 pixels.
- *Lamps* are given out in each frame by every settlement within 960 m, the distance at which they have faded out today, whether or not the blocks of the lamp are still, and with the ids that they have today. Vale's opening view stands 426 to 578 m from its settlements.
- *Folk and flags* are posed in each frame up to 800 m.
- *Places:* `pose::pose` takes faces, coats and tints from the index in the batch, so whoever moves has a place of their own in it for as long as they are in view: 96 places of six for parties, 64 of four for a settlement's folk, both by their number modulo the places, or the next free one. Free places are filled with dummies of a kind without lamps, which stand at the one far-off spot that the `frame` given to `pose` does not show; the walk over the blocks skips them. The `frame` is made up for this: the real view would drop scaled and raised figures wrongly. With more owners than places the nearest have them, and one in place is only pushed out by one that is a tenth nearer; the other parties are shown by their plaques.
- *Crossings:* standing bridges belong to the still blocks. Ford stones, ferries, skiffs and flood bars are worked out in each frame, as today, for the crossings in view.
- *Markers:* rings, chevrons and the way's dashes as today, but a dash is held against the view before anybody asks for its height; a way over the big map has 800.
- Groups, settlements, crossings and places are held against the view with their scaled reach at their real height, and against the sun's box if they can cast a shadow into it. What is left goes into the one stream buffer, sorted by the family of its surface (part 5), and within a family those first that no lamp reaches. Blocks that are out of view and can only cast a shadow into it go into the shadow map alone. The nearest first gains nothing once the depth is drawn first.

**5. The frame (`world_render.pmr`)**

- Shadow map; the depth of the blocks (a small program of its own; both declare `invariant gl_Position`, or the depths do not match); the blocks; the ground; the sky at the far end of the depth, so only where nothing stands; water; resolve and post. The second colour target exists only for a look that draws outlines. 4x MSAA stays. Shadows take four taps with the card's own comparison in place of nine by hand, which cannot be told apart.
- *The blocks' programs.* The battle's block shader is one program for every surface there is, 30,369 instructions on the Intel card, which runs it 8 pixels wide and out of registers: 19 ms for a million shaded pixels. The campaign makes ten programs out of the same text, each for one family of surfaces (5, 10, 19, 20, 21, 22 and 23 singly, leaves 9, what glows 24 to 29, and the rest), each with and without lamps, with the style fixed when it is compiled: some 820 to 1,310 instructions (5,200 for the rest) and a little over 5 ms for a million pixels. The switches are `#define`s in `client/shaders.pmr` whose defaults leave the battle as it is; there is no second copy of the text. As built, `block_order.pmr` sorts by family anew in each frame, some values are worked out per face instead of per pixel, and the last pass averages the four samples itself.
- *Lamps on blocks:* the vertex shader lists the lamps that reach a block, and leaves out those whose light is at most 2 % of what the sky alone gives there.
- *Noise on blocks* comes from one picture of 1024² with halvings, which holds the single noise and the sum of three. Cracks, moss, stains and the patches in leaves then lie elsewhere. Nothing fits without it (low 22.1 ms, near 17.0, a wall before the eye 27.7), and the owner chose it (2026-12-31, sheet `drive-calls/campaign-block-pattern` on the shelf), with about as many cracks in the plaster as today: the probe's pictures have slightly fewer, so where a crack begins is set anew for the picture's noise. It is a switch of its own, since the battle keeps today's pattern. As built, birch bark is cut from the unblurred noise, or its marks vanish from afar, and the water does not use the picture: that would save 0.16 ms.
- The near and far planes come from the camera: `near` is 0.8 of the way down to the highest thing on the land, at least 2 m and at most a quarter of the distance to what is looked at; `far` is just behind the furthest corner in view. Shadows fade out between 800 and 1,400 m, where their map covers only the middle of the view; Vale's camera ends at 792 m.
- A resize waits until the window has kept its size for 0.1 s, and a minimised window draws nothing.

**What it should come to**

- *Intel card, Vale's opening view:* shadow 0.5, blocks 4.5, ground 4 to 5.2 (a lamp over the whole picture costs 0.2), sky 0.7, water 0.4, resolve and post 2.6, UI 0.3: 13 to 14.3 ms. Painting a square costs it about 0.5 ms more. This holds for the opening view alone. Near a settlement and low over the ground blocks fill the picture, and there they take 45 and 136 ms today (p99, `perf-p3-before-deb19.log`). With the programs, lamps and noise of part 5 and a stand-in for the ground, frames take 13.8 ms near, 15.8 low, 12.0 in flight, and at most 15.4 with a wall or a roof filling the picture (p99, the worse of noon and dusk; flight by day, wall and roof at dusk). The hardest are the closest views at dusk, 16.6 ms p99 and 17.1 at worst over 576 of them (6 towns, 16 directions, 6 distances). The ground may therefore cost no more than the stand-in did (p99): 5.2 near, 3.4 low, 5.9 in flight, 6.0 in the closest views (`p3-blocks-probe-deb19.log`). If more room is needed: lamps left out below 5 % instead of 2 % give 0.4 ms there.
- *Start on the big map:* about 1.1 s of the 1.5 allowed (pack 0.16, cells and lattice 0.16, renderer 0.44, host 0.14, the rest 0.2), put together from measured parts.
- *Processor in Vale:* 2.9 ms p99 today, of 4.0. Making squares adds up to 1.7 ms to a frame, and posing can save 0.7 at most, so a fast flight is tight. The 1 ms for squares and trees is a number that can be turned; 0.5 is tried first if a flight goes over.

**Proofs**

- *Heights and weights* against the plain sums over everything, which live on in the test: 10,000 places each in both packs and in the big one. Heights within 7 cm (the 24 m lattice), weights equal.
- *One noise:* the processor's and the shader's, at some thousand places up to 5,000 m from the origin. No test opens a window, so this one runs in `mise run run:campaign-smoke`.
- *Standing on the ground:* at the distance from which a cell size is drawn, the drawn ground and `height_at` are less than 2 pixels apart at 999 of 1,000 places in settlements and at 98 of 100 on roads and in the open, and nowhere more than 6.
- *Squares:* for some thousand cameras, also at 21:9 and 32:9, the chosen ones cover what is seen exactly once; skirts reach lower than any gap, also where a river's bed ends (a step of up to 14 m); the camera thrown across the whole big map and through all zooms finds no hole, and panning turns nothing back to coarse that was fine.
- *Blocks:* nothing that a view without culling shows is missing, shadows from outside the view included, and the lamps chosen are the same. The blocks of a party and of a settlement's folk stay the same to the bit when others come and go.
- *Rivers* can be seen from every height: along the rivers of both maps the middle of the stream, or the river painted on the ground, shows at 999 of 1,000 places.
- *Look:* Vale from near, middle and far, at noon, at dusk with lamps, in rain and in flood, before and after, and the big map from far away, on a dert sheet. The owner judges it.
- *Cost:* criteria 1 and 4 in `STATE.md`, on deb19 and gpc21, in four views: the overview, near (60 m), low over the ground, and a flight across the map with a zoom from near to far.

**Order of work:** the steps P3.1 to P3.5 in `PLAN.md`.

---

### Stage P4 — Plates that can be read, and long lists in pages (`campaign_client/{map_view,panels,palette,main}.pmr`)
No edit to `client/ui/{layout,draw}.pmr`.

**What is slow, measured on the merged P3.2 (`1957d5ab`).** On the Intel host the whole interface is built in 0.14 ms at the median on the big map and 0.044 ms on Vale, the mouse's search over 1,000 settlements included: the mouse needs no index and no grid. Two things are slow:
- From high up all 1,000 settlement plates are drawn, one over another, so none can be read, and the Intel card takes 6.5 ms for them (Vale: 0.26 ms).
- Three lists build every row in every frame. Rough figures from the loaded `gpc21`, medians: people 111 ms to build and 219 ms a frame (5,000 rows, 38.7 MB of the frame's arena), roads 77 and 128 ms (2,405 rows, 18.1 MB), settlements 18 and 31 ms (1,000 rows, 17.0 MB). Offices (128 rows) make a frame of 9.5 ms; everything else stays below 2.5 ms.

1. **One list of what lies over the map, made once a frame** (`map_view::list_map_marks`), before the mouse is looked at, and used for the drawing, for the mouse and for the compass's corner. Each mark carries its rectangle and what it stands for, so what is drawn, what is hit and what is left out cannot differ.
2. **Which marks are shown.** They are taken in a fixed order, and one that would lie over a mark already taken is left out; at most 96 are taken. The order: the company's own badge, the other party of an encounter, the settlement the company is in, hostile parties, settlements by tier, then population, then number, crossings, other parties. It never asks for the distance or the time, so plates do not flicker while the camera moves. A thing under the mouse always shows its plate, drawn over the rest and pushing none away, so what the mouse meets does not depend on what it met the frame before.
3. **The mouse** meets the plates that are shown first, then the bodies, shown or not and the nearest first, those of parties before those of settlements. A plate lies over whatever stands there and names what a press is meant for. With the bodies first, as it was built at first, a press on 76 of 83 plates of the big map entered another town than the one named (the fresh review, 2026-12-31). Crossings are not met.
4. **Long lists in pages of 25** (`panels::long_list`): it takes the section, the number of rows and a block that draws row `i`, and calls the block only for the rows of the page. Up to 25 rows look as they do today; above that a line with the range, the total and buttons for the first, previous, next and last page stands over them. The page of each section is kept in `CampaignUiState`, held within the pages there are in every frame (rows can vanish), and turning it scrolls back to the top. Coming to a town or leaving it turns the lists of the town to their first page and no others. Who owns or knows what is sorted out before, as a list of indices; no text is made and nothing is looked up for a row that is not shown. All lists whose length comes from the pack or grows in play go through it, those of `campaign-skills` too (its session asked for this shape).
5. **Rows are named after the thing, not after the place in the page**, so that a press begun on one row cannot end on another when the list moves under it.
6. **Accounts, obligations and rights stand newest first**, since in pages the newest would otherwise be on the last one.
7. **Blanks of a mirror** (`-1`, or a number past the end of what the seat was told) are passed over or shown as `--`: the panels index `people[creditor]`, `people[issuer]`, `people[holder]` and others unchecked today.

Wanted: on `deb19.lan` with the big map and any panel open, the frame's budget of 8.0 ms (p99) and 12.0 ms (max), 16 MiB of the frame's arena; the interface within 1 ms of the Intel card from high up. Dropped from the plan of P0, since the figures give no reason for them: a grid for the mouse, an index of residents by settlement, one shared pass for what is visible (the scene's lists since P3.3 are made from the picture's reach).

## Alternatives considered
1. **Running loopback `CampaignServerNet` on a background thread:** Rejected (`L-YIIHWFQG5A7WSGL2`: Pomar spawned threads cannot call `#alloc`). Keeping loopback in-process with `< 0.05 ms` (Vale) / `< 1.0 ms` (5k) delta encode/apply preserves identical solo/co-op UDP architecture (`D-Y2CTB5SOQUWWXMAL`) and clean battle switching.
2. **Compressed full-world snapshots:** Rejected; still megabytes each time, all of it decoded, and private matters reach every seat.
   **Stamps of change at each place that alters the state, with tombstones, a ring of events, epochs and four channels** (the design of Stage P2 until 2026-12-30): Rejected before it was built. It saves working out a view that costs little, and one forgotten stamp is a client that is wrong without anybody seeing it.
   **A party's course sent once and played on by the client:** Rejected. It saves little of what is a small datagram, and the client would have to know all that turns or slows a party.
3. **Sending a carter by the one or two roads over which its seller was found:** Rejected. The seller is chosen by what the goods cost on arrival, and a way over three or more roads can be cheaper for the party that goes there.
4. **A timing wheel that moves parties only when something about them changes:** Built, then removed (owner, 2026-12-30). It saved about 22 ms of a simulated day and nothing visible in a frame, every reader of a position had to know of it, and it made other decisions than the plain steps.
5. **One mesh and one larger texture for the whole land:** Rejected. At 200 km even 4096² gives 1.2 m a texel, everything has to be made at the start, and the Intel card pays for triangles that are smaller than a pixel.
6. **Working out a square's roads and fields on the processor and sending them up:** Rejected. It takes some milliseconds a square where the GPU takes a few tenths, and would call for a thread.
7. **Editing protected `client/pose.pmr` or `client/ui/layout.pmr`:** Rejected (files of M2). The stage does without.

## Risks & open questions
- **Intel HD 630 at 1080p with 4x MSAA:** the probe's sum leaves 2 to 4 ms of room. If the real thing needs more than 16.67 ms, the choices go to the owner on a dert sheet; the look is never lowered silently.
- **Memory of the pictures:** 160 slots are 119 MB, on the Intel card out of the machine's own memory. Fewer would do for Vale (80), at the price of more painting.
- **The near view on the Intel card:** grass, pebbles and puddles then fill the whole picture, and the probe did not look at it. If it is too dear, the finest squares take the grass into their picture.
