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
  - Quadratic AI scans (`nav.pmr:1661-1969`) with no party spatial grid and a global raider AABB; missing `dist^2` early-out in `can_party_see_party`; `O(P)` `check_encounters`; 16x redundant cell costs & unbounded node expansions in NavGrid A*; pathological DDA string-pulling (`1.15x` vs `1.282` arable); `O(H + R)` `edge_cost_for_party` per relaxed edge in `route_party_to`; `O(|rights|)` scans inside pathfinding; `O(N_oblig)` delivery scan (`sim.pmr:2027`), `O(N_people + W * A)` witness enumeration (`sim.pmr:2319`) & `O(A^2)` `enquire_person`; double-`sqrt` `edge_polyline_point` per minute; `O(Cells * Features * Segs)` `build_nav_grid`; bump-arena leaks in `NavPlanner` heap & `fmt()` event strings.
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
| `full_day_ms` (00:00->24:00, non-mutating) p50 / p99 (10 samples) | `2,261.9 / 3,331.2 ms` | `2,230.4 / 3,589.4 ms` | `p99 <= 25.0 ms` (10+ samples) |
| `scheduled_0600_tick_ms` p50 / p99 (10 samples) | `69.19 / 84.58 ms` | `66.10 / 79.09 ms` | — |
| `frame_1x_ms` (24h fresh sweep, 7200f) p99 / max | `3.488 / 73.922 ms` | `3.991 / 76.175 ms` | `p99 <= 0.5 / max <= 4.0 ms` |
| `frame_4x_ms` (24h fresh sweep, 1800f) p99 / max | `4.036 / 73.990 ms` | `4.879 / 76.157 ms` | `p99 <= 1.0 / max <= 4.0 ms` |
| `frame_12x_ms` (24h fresh sweep, 600f) p99 / max | `10.231 / 79.327 ms` | `12.081 / 82.674 ms` | `p99 <= 2.0 / max <= 4.0 ms` |
| Activity (`activity_valid=YES`): carters / replans / flee+pursuit / moving | `15,307 / 110,960 / 20,960 / 3,824` | `15,307 / 110,960 / 20,960 / 3,824` | All positive (`CHARTER`) |
| `tracks_sim`: written / evicted / `min_evict_age` / hits / misses | **`860,941 / 860,941 / 2.00 min`** (`3200 / 22400`) | **`860,941 / 860,941 / 2.00 min`** (`3200 / 22400`) | Size `MAX_TRACKS = 65536` (>=720m TTL) |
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
| Vale 1x Release `startup` (`first_submit` / `first_gpu_done` / `total_usable`) | `9.91 / 58.70 / 978.09 ms` | `11.02 / 22.33 / 5,731.83 ms` | `first_gpu_done` usable `<= 1,500 ms` (on 1k/5k!) |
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
2. **RTX 3080 Ti (`gpc21`, 300/300 samples):** warmed inclusive `gpu_frame_ms = 1.55–1.61 ms` (`passes_sum = 1.51–1.57 ms`, `unmeasured = 0.044 ms`), with `ground` (`0.73–0.75 ms`), `blocks` (`0.33–0.36 ms`), and `resolve_post` (`0.21 ms`) dominating (`water = 0.007 ms` once clocks stabilize; earlier `1.50 ms` observation did not reproduce on warmed 300-frame runs).
3. **Track retention sizing (`tracks_sim`):** 5,000 parties (`3,824` moving at peak) wrote **`860,941` tracks over 10 days** (~`86,094/day`, ~`43,047` per 12h TTL). Under the current 256-slot cap, tracks evict after **`2.00 minutes`**. Setting **`MAX_TRACKS = 65536`** (~4.7 MiB ring buffer) preserves full 12-hour (`720 min`) TTL retention with >50% headroom and zero premature eviction!

---

## Approach

### Stage P1 — Simulation Overhaul & Save v4 (`core/campaign_world/`, `core/campaign_save/`)
Authoritative layout changes and `SAVE_VERSION = 4` ship **together in Stage P1** so save/resume compatibility never breaks silently.

1. **Lift hard scaling caps & index loader (`load.pmr`, `campaign_world.pmr`, `campaign_save.pmr`):**
   - Raise loader caps cleanly for 10k+ scale (nodes, edges, people, households, offices, parties) and replace linear `find_id_in_*` (`load.pmr:130-148`) with O(1) string hash tables during pack load.
   - Increase `MAX_NAV_CELLS` to `262144` (supporting `512x512` at `~0.4 km` cells across 200x200 km), `MAX_ROUTE_HOPS = 256`, `MAX_WAYPOINTS = 64`.
   - **Size `MAX_TRACKS = 65536` from empirical 10-day track telemetry:** Stage P0 Round-3 measured `860,941` tracks written over 10 days at 5,000 parties (`~43,047` per 12h TTL, `3,824` peak moving parties, evicting after `2.00 min` under the 256 cap). Sizing `MAX_TRACKS = 65536` (~4.7 MiB ring buffer) preserves full 12-hour (`720 min`) TTL retention with >50% headroom, while deterministic FIFO overwrite removes any evicted slot cleanly from `TrackSpatialGrid` before inserting the new track — verified by ring-overwrite unit test and empirical eviction-age reporting!
   - **Unbounded hostile identity tracking (`core/campaign_net/host.pmr`):** replace the 64-bit `sighted_hostile_mask` with a dynamic sorted/hashed hostile identity set (`Array[int]` / dynamic bitset sized to `world.parties.len()`) so one hostile leaving while another enters ALWAYS triggers FF cancellation even beyond party index 63.
   - **Add `prev_heading_rad: f64` to `PartyState`**, include it in `digest.pmr`, and bump **`SAVE_VERSION = 4`** in `core/campaign_save/campaign_save.pmr` (supporting `prev_heading_rad`, lifted `MAX_TRACKS`, `MAX_ROUTE_HOPS = 256`, `MAX_WAYPOINTS = 64`, and replacing the `O(H^2)` lot dedup + `O(E^2)` encounter dedup in `decode_world` with O(1) open-addressed hash tables!).

2. **Bit-Exact O(`good_count`) Cargo & Canonical O(1) Holdings Index (`holdings.pmr`):**
   - **Preserve canonical `world.holdings` order verbatim** (never recycle/shuffle non-aftermath slot order, keeping `digest.pmr` and save/resume bit-identical; `compact_aftermath_lots` continues cleaning zero aftermath lots and rebuilding indices deterministically).
   - **O(1) lookup for ALL lot kinds:** add a compact open-addressed hash table `lot_hash` keyed by `(owner_kind, owner_id, custodian_kind, custodian_id, good_id) -> lot_idx` (rebuilt in `rebuild_holding_caches`, updated on `add_stock` / `compact_aftermath_lots`), keeping fast direct-array paths for `(Settlement, Settlement)` and `(Party, Party)`.
   - **Bit-exact O(`good_count`) `recompute_party_cargo_kg`:** maintain exact integer `party_custody_good_qty: Array[int]` indexed `[party_id * good_count + good_id]` across ALL holdings in party custody irrespective of owner (`add_stock`, `consume_free_stock`, `transfer_stock_atomic`, `settle_reserved_stock_atomic`, including same-custodian owner changes where net delta is 0!). `recompute_party_cargo_kg(party_id)` computes the `f64` sum in canonical `g = 0..good_count-1` order from `party_custody_good_qty` — identically in both live play AND `rebuild_holding_caches`! Result: O(`good_count`) = ~6 ops instead of 40,000, with **zero IEEE-754 floating-point drift** between live runs and save->resume runs (Gate B).

3. **Uniform 2D Spatial Grids (`PartySpatialGrid`, `TrackSpatialGrid`):**
   - Flat CSR/counting-sort grid over outdoor alive parties, refreshed deterministically in ascending party order with zero steady-state allocations.
   - `can_party_see_party` checks `dx^2 + dy^2 <= max_possible_sight_km^2` FIRST before any skill or `nav_terrain_at` call, while preserving docked co-location (`at_settlement >= 0`), active encounter exceptions, and post-movement visibility identically.
   - `step_party_ai`, `check_encounters`, and host hostile sighting query only grid cells within radius, collecting candidate party IDs in **canonical ascending order** so tie-breaking on equal-distance candidates is 100% identical to linear scan!
   - `TrackSpatialGrid` indexes active tracks by cell with clean eviction on ring overwrite so `can_party_see_track` checks only nearby cells.

4. **Fast Pathfinding, Exact Full-Graph Routing, Road Kinematics, Exact 06:00 Economy & Zero Leaks (`nav.pmr`, `sim.pmr`, `actions.pmr`):**
   - **Precomputed road arc-lengths (`edge_arc_lens`):** computed once at `World.create`, turning `edge_polyline_point` into O(log W_seg) with zero `sqrt` calls per minute.
   - **Exact Full-Graph `route_party_to` Optimization (NO unsafe 1-/2-hop shortcut!):**
     - `find_cheapest_supplier` ranks 1-/2-hop suppliers by landed trade cost, whereas `route_party_to` chooses the optimal unrestricted graph route by party traversal cost (which can legitimately pick a cheaper 3+ hop path over an expensive direct edge!).
     - Therefore we **NEVER** bypass `graph::route_to_dynamic` with a 1-/2-hop discovery edge sequence. `core/graph.pmr:395` `route_to_dynamic` ALREADY runs generation-stamped admissible Euclidean A* (`O(1)` reset per search, binary heap, exploring only ~5–30 nodes for nearby 1-/2-hop suppliers). Its entire bottleneck was calling `party_cargo_weight_kg` (`O(H)`) and `party_has_edge_passage` (`O(R)`) inside `edge_cost_for_party` on every relaxed edge!
     - By hoisting `load_need` (O(`good_count`) bit-exact cargo) and `leader_free_silver` ONCE before calling `graph::route_to_dynamic`, replacing `party_has_edge_passage` with an **O(1) active passage-rights index**, and raising the stack route scratch from `64` to `MAX_ROUTE_HOPS = 256`, every morning dispatch runs the **100% exact full-graph A*** in ~3–5 µs with guaranteed bit-identical optimality across cheaper 3+ hop paths, differing surface costs, accumulated tolls, overlapping passage rights, parallel edges, and equal-cost ties!
   - **No 06:00 time-slicing:** keep exact 06:00 morning planner semantics untouched so all Gate A counterfactuals remain exact.
   - **O(1) active passage-rights index** keyed by `(holder_person, scope, target_id)` (handling overlapping multiple rights with differing expiry timestamps cleanly by tracking max active `expires_at_min` or compact per-holder bucket!).
   - **Fast `NavGrid` A\* & Safe Monotone DDA String-Pulling:**
     - Cache `load_need` once per search; evaluate each orthogonal/diagonal neighbor cell cost once (passing orthogonal passability booleans into diagonal corner checks instead of recomputing 16x); pre-size binary heap with `.clear()` (zero arena growth!).
     - Bounded deterministic node-expansion cap (`MAX_NAV_EXPANSIONS`, e.g. `16384`): return an explicit `NavPathResult { status: Arrived | Partial | Blocked, ... }`. When `Partial`, follow the best closest-to-goal strictly-progressing path (verifying `best_dist < start_dist` and NEVER bypassing water, corner, portal, permission, or load checks), scheduling a replan on reaching the partial endpoint; if no progress exists, return `Blocked` cleanly.
     - Replace the pathological `1.15x` off-road graze rejection in `nav_segment_clear` with an exact monotone cell-walk (checking every crossed cell along the segment with proper road-corridor tolerance and strict water/portal/permission checks — NO false-monotonic binary search!).
   - **AABB-culled `build_nav_grid`:** expand each feature's bounding box by `radius_km` (plus `0.9 km` riverbank margin for rivers) and preserve exact feature overlap/overwrite order.
   - **Canonical ascending-order active-movers list:** maintain active outdoor movers + parties needing idle `prev_x/prev_y/prev_heading` sync (explicitly resetting `prev_x = x, prev_y = y, prev_heading = heading` on transition to idle/docked/cooldown per `sim.pmr:1190-1210`!), use `world.node_grid` in `nearest_domestic_settlement`, use scalar `party_speed_km_day` in hot movement, and use `reprice_node(node_id)` on single-node player trades.
   - **Indexed schedules, obligations, witnesses & bounded chronicle:**
     - Maintain active-only indices for `offers`, `rights`, `obligations` (plus per-offer / per-target-node open-obligation lookup eliminating `sim.pmr:2027` linear scan), per-node resident person index (eliminating `sim.pmr:2319` full-world people scan for witnesses!), and per-person `accounts` index (eliminating `O(A^2)` in `enquire_person`).
     - Replace `fmt(world.allocator, ...)` chronicle allocations with fixed inline `FixedText` ring buffer, and audit growing occurrence/encounter/account/receipt retention so steady-state simulation allocates **0 B/day** in `world.allocator` (separately distinguishing retained gameplay events from allocator leaks!).
   - **Differential test suite:** prove bit-exact / invariant-exact parity across save -> resume -> continue, cheaper 3+ hop supplier alternatives, differing surface costs, accumulated tolls, overlapping passage rights, parallel roads, equal-cost ties, equal-distance AI ties, simultaneous arrivals, track ring overwrite, and >64 hostile identity tracking!

---

### Stage P2 — Wire Replication (`NET_VERSION = 4`), Persistent Client Mirror & Smooth Motion (`core/campaign_net/`, `campaign_server/`, `campaign_client/{battle_mode,map_view,main}.pmr`, `mise-tasks/`)

1. **Per-Seat Filtered Baseline & Reliable Convergence Protocol (`NET_VERSION = 4`, `HOST_SNAP_VERSION = 4`):**
   - **Authoritative host invariant:** host keeps the full authoritative `cw::World` (exact `state_digest` invariant preserved for sim, save/resume, and 60 Hz vs 15 Hz step-size invariance).
   - **Per-seat privacy projection (`project_world_for_seat(host.world, seat)`):**
     - NEVER serializes hidden parties outside the seat's visibility (`can_party_see_party` + player party + active encounter opponent), other seats' `last_heard` / `pins` / private offers / private battle keys, or covert `private_terms` on occurrences unless that seat's person holds an account with `knows_private_terms == true`!
   - **Cross-Channel Ordering & Epoch Invariants (gating ALL 4 channels):**
     1. **`baseline_epoch: u32`** is carried on every message across Channels 1–4. Any packet whose `baseline_epoch != client.baseline_epoch` (except a newer `baseline_epoch` opening a fresh baseline sync) is immediately discarded.
     2. **Per-seat per-party `aoi_gen: u16`** increments every time a party enters or re-enters a seat's AoI (recorded in Channel 1 baseline and Channel 2 AoI-enter upserts, and echoed in every Channel 3 `S2C_MotionFrame` sample). Client applies a motion sample ONLY iff the party is currently active in the client mirror AND `sample.aoi_gen == mirror_party.aoi_gen`. Thus a delayed pre-exit motion sample (`aoi_gen = k`) can NEVER resurrect a tombstoned party or overwrite a newly entered incarnation (`aoi_gen = k + 1`), and motion arriving before reliable AoI entry is safely dropped.
     3. **`required_state_rev: u32`** is carried on Channel 4 `S2C_BattleTransition`. Client buffers a valid transition for its current `baseline_epoch` and commits the mode transition ONLY once `client.applied_rev >= required_state_rev`, sending `C2S_TransitionAck` strictly post-commit. A `baseline_epoch` resync discards older-epoch buffered transitions and the server re-emits the active battle phase bound to the new `baseline_epoch` once baseline sync completes.
   - **Channel 1 — One-Time / Resync Filtered Baseline (`S2C_BaselineChunk`):**
     - Tagged with `baseline_epoch: u32`, `baseline_rev: u32`, `baseline_event_id: u32`, `total_chunks: u16`, `chunk_index: u16`, `chunk_payload <= 1100 B` (total UDP payload strictly `<= 1200 B`).
     - Client sends selective missing-chunk NACK/ACK (`C2S_BaselineAck { baseline_epoch, contiguous_chunk, missing_bitmap }`) so a single lost chunk never restarts a multi-chunk baseline!
     - Once all chunks arrive and pass CRC/length validation, client atomically installs the baseline into its **single persistent client mirror `World`** (constructing `NavGrid`, `Graph`, `NodeSpatialGrid` **EXACTLY ONCE per session** — never rebuilt per tick!), sets `client.baseline_epoch = baseline_epoch`, `client.applied_rev = baseline_rev`, `client.applied_event_id = baseline_event_id`, clears stale motion buffers & partial delta reassembly, and sends `C2S_StateAck { baseline_epoch, applied_rev, applied_event_id }`!
   - **Channel 2 — Reliable Atomic Cumulative State Patches (`S2C_StateDelta`):**
     - **Single consistent revision model (Atomic Cumulative Patches `base_rev -> target_rev`):**
       - Server maintains each seat's `acked_rev`, `acked_event_id`, replicated AoI map `(party_id -> aoi_gen)`, and per-entity `dirty_rev` timestamps (plus bounded ring of recent append-only events/chronicles/receipts tagged with monotonic `event_id`).
       - Whenever a seat has unacknowledged state changes (`seat.acked_rev < host.current_rev`), server builds ONE **atomic cumulative patch** spanning `base_rev = seat.acked_rev` to `target_rev = host.current_rev`, carrying:
         - Full-replacement state (never relative `+=` diffs!) for every visible entity/settlement/edge/track/encounter/aftermath/seat-private record with `dirty_rev > base_rev` (including explicit AoI enter with new `aoi_gen` and explicit tombstones for every party/track/encounter that left AoI, docked, died, or disappeared since `base_rev`), AND
         - Every seat-visible append-only chronicle/receipt/occurrence event with `event_id > seat.acked_event_id`.
       - **Bounded fragmentation & reassembly:** patches exceeding `1100 B` split into `(frag_idx: u8, frag_count: u8)` datagrams (each UDP payload `<= 1200 B`, capped at `MAX_DELTA_FRAGS = 64`). If a cumulative patch exceeds `MAX_DELTA_FRAGS` (or `seat.acked_event_id` falls behind the bounded event ring), server cleanly bumps `baseline_epoch` and starts a fresh Channel 1 filtered baseline sync!
       - **Conflict-free convergence & post-apply ACK:** client reassembles fragments for the newest `(baseline_epoch, target_rev)` in a fixed-capacity buffer (discarding superseded partial older `target_rev` buffers). Once all `0..frag_count-1` fragments arrive and pass CRC/length validation, client checks `pkt.baseline_epoch == client.baseline_epoch` AND `pkt.base_rev <= client.applied_rev` AND `pkt.target_rev > client.applied_rev`:
         - If `pkt.base_rev > client.applied_rev` (a gap, e.g. client at 40 received `41 -> 42`): client rejects the patch and re-emits `C2S_StateAck { applied_rev = 40 }`, causing the server to emit `(40 -> 42)`!
         - If `pkt.target_rev <= client.applied_rev` (duplicate/late older patch): client drops it and re-emits `C2S_StateAck { applied_rev }`!
         - If `pkt.base_rev <= client.applied_rev < pkt.target_rev` (exact match OR coalesced superset, e.g. client at 40 or 41 receiving `(40 -> 42)`!): because every entity op is an idempotent full-state replacement covering ALL changes in `(base_rev, target_rev]` and append-only events skip `event_id <= client.applied_event_id`, client applies ALL fragments **atomically in one pass**, advances `client.applied_rev = pkt.target_rev` and `client.applied_event_id`, and **ONLY THEN** sends `C2S_StateAck { baseline_epoch, applied_rev, applied_event_id }` (fixing `transport.pmr:1191`!).
       - **Memory ownership:** mirror strings/variable records live in fixed-capacity `FixedText` or dedicated mirror ring buffers (zero per-tick arena growth, zero dangling slices on record replacement!).
   - **Channel 3 — Replaceable 20 Hz Quantized Motion Frames (`S2C_MotionFrame`):**
     - Unreliable, replaceable UDP datagrams (`<= 1200 B` payload each, max `SNAPSHOT_BURST_MOST` datagrams per tick) carrying `baseline_epoch`, `motion_seq`, `host_real_s`, `host_sim_min_f64`, `sim_speed_mult`, `world_motion_epoch`, and quantized party transforms (`party_id: u16`, `aoi_gen: u16`, `tier: u8`, `motion_epoch: u8`, `x_q24: u32`, `y_q24: u32`, `heading_q12: u16`, `flags: u8` -> ~17 B/party, ~64 parties per 1,100 B packet!).
     - **AoI + Near/Far Tiering:** server queries `PartySpatialGrid` for parties visible to the seat; near parties (closest/player/encounter) update every 20 Hz tick (`50 ms`), while large visible sets apply round-robin far-tier pacing (`10 Hz` / `5 Hz`), keeping per-seat IPv6+UDP wire rate `<= 1.5 Mbit/s` mean / `<= 3.0 Mbit/s` peak and UDP payload `<= 1232 B`.
     - Dropping a motion packet NEVER drops authoritative state (state lives strictly on Channel 2!).
   - **Channel 4 — Reliable Generation-Bound Battle Transitions (`S2C_BattleTransition` + `S2C_BattleInvite`):**
     - Replaces `host.pmr:846`'s full-world snapshot preflight with a dedicated, generation-bound `S2C_BattleTransition` (carries `host_incarnation`, `baseline_epoch`, `battle_gen`, `required_state_rev`, `phase`, masks, `verdict_hint`, and chunked reliable `BattleSpec` when `has_spec`, preflighted against a generous `MAX_BATTLE_SPEC_BYTES` budget — NOT constrained by full-world size!).
     - Preserves Stage 6B guarantees verbatim: Idle pre-battle checkpoint BEFORE entering `Preparing`, rollback on preflight/checkpoint failure, private directed `S2C_BattleInvite` with `C2S_InviteAck`, and `C2S_TransitionAck` sent ONLY AFTER client mirror commits the transition once `applied_rev >= required_state_rev`!
   - **Lifecycle, Session & Gate B Invariants:**
     - Maintain `host_incarnation`, `session_token`, wrap-safe 32-bit sequence math, stale-packet rejection, and clean mirror reset on reconnect/incarnation change.
     - Retain exact authoritative host `state_digest` tests (60 Hz vs 15 Hz, save/resume) AND add canonical **`seat_projection_digest(world, seat)`** equality tests proving the client mirror matches `project_world_for_seat(host.world, seat)` under:
       - Lost intermediate revision followed by coalesced cumulative patch (`40 -> 42` after dropping `40 -> 41`),
       - Lost final dirty update / lost final tombstone,
       - Multi-fragment patch loss & reassembly,
       - Packet duplication & reordering,
       - Delayed pre-exit motion arriving after tombstone or after AoI re-entry (`aoi_gen` guard) & motion arriving before AoI entry,
       - Battle transition delivery racing baseline resync (`baseline_epoch` + `required_state_rev` guard),
       - Reconnect at every `BattlePhase`,
       - Two seats with distinct private data (plus raw wire-byte inspection proving zero private-data leakage!).
   - **Standalone `campaign-server` pacing & release play task:**
     - Fix `campaign-server` IEEE-754 broadcast drift (exact integer 3-tick @ 60 Hz = `50.000 ms` = 20 Hz) and adopt `core/net/pace::Pacer`.
     - Keep `CampaignServerNet` in-process for solo loopback (respecting `L-YIIHWFQG5A7WSGL2`), using the exact same UDP protocol as co-op (`D-Y2CTB5SOQUWWXMAL`).
     - Add `mise-tasks/build/campaign-release` writing to a **distinct release binary path** (`$HAS_OUT/campaign-release`) separate from debug (`$HAS_OUT/campaign`) so task caching never confuses debug/release binaries, wire `mise-tasks/run/campaign` to run the release binary, and run `--smoke-live-battle` on BOTH debug and release!

2. **Monotonic Continuous Motion Time Model, Shared Presentation Module & Smooth Damped Camera (`host.pmr`, `core/campaign_net/motion.pmr`, `map_view.pmr`, `main.pmr`):**
   - **Step-size-independent 20 Hz host sampling:**
     - Keep authoritative discrete 1-minute sim intact (`CLOCK_SUBTICKS_PER_SEC = 3600`).
     - Advance host time along an exact integer subtick timeline (`50 ms = 180 subticks`). Whenever a host step (whether 60 Hz or 15 Hz!) crosses one or more 180-subtick boundaries, advance the simulation up to each exact boundary and sample `lerp(prev_pos, cur_pos, boundary_phase)` and `lerp_angle(prev_heading, heading, boundary_phase)` AT THAT EXACT BOUNDARY (not retroactively from the end of a coarse 15 Hz or 12x step!).
     - At 1x (`120 s/day`), each 50 ms boundary advances `0.600 min` uniformly; at 6x, `3.600 min` uniformly; at 12x, `7.200 min` uniformly — **zero beat frequency**!
   - **Explicit discontinuity handling (`motion_epoch`):**
     - Increment a party's `motion_epoch` (or world `world_motion_epoch`) on ANY discontinuity: pause/resume, FF speed change, arrival/stop, encounter open/close, battle enter/exit, dock/undock, teleport/respawn, or baseline resync/reconnect.
   - **Shared Client Presentation Module (used by BOTH `campaign_client` and `bench-net`):**
     - Place `ClientPartySmooth` (6-sample ring buffer per party, zero per-tick allocations) and `eval_party_visual_state` in a shared campaign-owned module so standalone `bench-net` and rendered `campaign_client` execute the exact same interpolation/playout algorithm and can never silently diverge!
     - Client tracks a smooth monotonic `render_host_s` trailing `latest_host_real_s` by `90 ms` (~1.8× nominal 50 ms near-tier interval), adapting cleanly per tier for far-tier parties, freezing cleanly during pause/encounter/aftermath, and reseeding immediately whenever `motion_epoch` or `aoi_gen` changes (eliminating overshoot across stops, docks, or teleports!).
     - Under packet loss, extrapolate along last velocity for at most `100 ms` then hold smoothly (and gently blend over `100 ms` upon next sample receipt). Interpolate `heading_rad` via shortest-arc angle lerp.
     - Smooth exponential-damped `follow_party` camera (`alpha = 1 - exp(-k * dt_s)`, `k ~= 16.0`), updating camera input BEFORE hover hit-testing (zero 1-frame lag!).
     - Verify actual displayed party & camera displacement at 60/120/144 Hz and variable frame intervals across 1x/4x/6x/12x, speed transitions, stops, and packet loss!

---

### Stage P3 — 3D Terrain, Static Chunk VBOs, M2-Safe Per-Actor Tiered Posing & Profiled GPU Optimization (`campaign_client/world_{geom,scene,render,shaders}.pmr`)

1. **Conservative `WorldTerrain` Acceleration & Camera-Relative Scene-Bounds Depth (`world_geom.pmr`):**
   - Spatially grid road segments, terrain features (expanded by `radius_km` + riverbank margin, preserving original overlap/tie order and inserting long segments into every crossed tile!), and nodes during `WorldTerrain.build`.
   - Spatial bridge grid so `walk_surface_y` is O(1).
   - **Conservative camera-relative `near_m` / `far_m` (ZERO clipping at both zoom extremes & all map corners!):**
     - Project all 8 corners of the world + scenic-rim + building-ceiling AABB `[-SCENIC_APRON_M, world_w_m + SCENIC_APRON_M] × [terrain.min_y_m - 10, terrain.max_y_m + 60] × [-SCENIC_APRON_M, world_h_m + SCENIC_APRON_M]` onto the camera forward axis `dot(corner - eye, forward)`.
     - Set `far_m = max(600.0, max_corner_depth * 1.05, dot(target - eye, forward) + 200.0)`: strictly encloses the camera target, every map corner, every hill/tower, and the scenic rim at BOTH `CAM_MIN_DIST_M = 44 m` AND `max_cam_dist_m = 7920 m` (200x200 km) / `792 m` (Vale)!
     - Set `near_m`: when `eye.y > max_top_y` (`terrain.max_y_m + 45.0`) and all 4 frustum corner rays + bottom-center ray point downward (`ray.y < -0.05`), compute exact minimum forward depth `min_plane_z = min_ray((eye.y - max_top_y) * dot(ray, forward) / (-ray.y))` to the ceiling plane `y = max_top_y`, and set `near_m = clamp(min_plane_z * 0.75, 2.0, min(cam.zoom_dist_m * 0.25, far_m * 0.01))`; otherwise `near_m = 2.0`.
     - Verify by unit test across Vale and 200x200 km at min zoom, max zoom, min/max pitch, and all 4 map corners: `near_m > 0`, `near_m < target_depth < far_m`, no visible corner clipped, and crisp 24-bit depth ratio (`~100` at max zoom)!
   - Coarse-to-fine adaptive `raycast_ground_km` (ray-AABB + conservative step bound + binary refinement), validated differentially against the brute-force reference at grazing angles and narrow ridges!
   - Spatially chunked indexed terrain tiles (frustum-culled per frame) + scaled road/biome data texture (`1024`–`2048` for big maps). Compute `CamFrame` once per frame.

2. **M2-Safe Per-Actor Tiered Posing, Transformed Bounds Culling & Static Chunk VBOs (`world_scene.pmr`, `world_render.pmr`):**
   - **Zero edits to forbidden `client/pose.pmr`!**
   - **Transformed final-space culling (fixing flat-space pose mismatch):**
     - Compute every dynamic actor's **final lifted & scaled campaign-world bounding sphere** `(world_x, ground_y + center_y * scale, world_z, radius * scale)` FIRST in `world_scene.pmr`.
     - Test that final bounding sphere against **BOTH** the camera frustum (main visibility) **AND** the directional sun shadow frustum (shadow-caster visibility).
     - Pass **`frame = none`** to `pose::pose` (so `pose::pose` NEVER applies an unadjusted flat-space frustum cull that could discard a lifted/scaled actor!), while passing a campaign-distance-consistent `eye` (scaled by `1 / PARTY_SCALE`) so `Detail.Tiered` chooses accurate apparent-size LOD tiers.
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
3. **Pagination / virtualization BEFORE formatting & nested scans in `panels.pmr`:** paginate EVERY large tab in `[N] Reference` (`Settlements`, `People`, `Roads`, `Goods`/`Offices`), `[J] Ledger` (`Treasury`, `Accounts`, `Obligations`, `Pins`/`Rights`), and Settlement (`Overview`, `Residents`, `Offers`) to ~25 rows/page BEFORE formatting strings, running per-row office/account lookups, or emitting UI boxes, plus per-node resident index and O(1) account dedup. Verify via `--bench-panel <modal:tab>` across every large tab (confirming `panel_rows_emitted > 0`) + dense-cluster, label-overlap, page-change, disappearing-row, and stale-click unit tests!

## Alternatives considered
1. **Running loopback `CampaignServerNet` on a background thread:** Rejected (`L-YIIHWFQG5A7WSGL2`: Pomar spawned threads cannot call `#alloc`). Keeping loopback in-process with `< 0.05 ms` (Vale) / `< 1.0 ms` (5k) delta encode/apply preserves identical solo/co-op UDP architecture (`D-Y2CTB5SOQUWWXMAL`) and clean battle switching.
2. **Compressed full-world snapshots:** Rejected; still megabytes per tick and forces full decode. Separated filtered baseline + reliable atomic cumulative state patches + 20 Hz quantized motion mirrors battle's proven architecture (`D-HIF5COZLUTITDA4D`).
3. **Reusing 1-/2-hop `find_cheapest_supplier` edges in `run_morning_planner`:** Rejected (`astra` r2 #4): a 1-/2-hop supplier chosen by landed trade cost can have a cheaper 3+ hop party traversal route under `route_party_to`. Optimizing exact `graph::route_to_dynamic` via hoisted cargo/silver and O(1) passage rights achieves microsecond routing with 100% exact optimality.
4. **Time-slicing 06:00 morning economy across multiple simulation minutes:** Rejected for Stage P1 because interleaving events would alter exact Gate A counterfactual semantics; optimize exact 06:00 directly first.
5. **Editing protected `client/pose.pmr` or `client/ui/layout.pmr`:** Rejected (forbidden M2 files). Transformed bounds culling + per-actor `pose::pose(..., frame = none)` + full `Instance` re-stamping in `world_scene.pmr` and pre-layout pagination in `panels.pmr` solve both cleanly inside campaign-owned files.

## Risks & open questions
- **Intel HD 630 1080p headroom at 4x MSAA:** Once the quiet inclusive GPU breakdown is captured in P0, if 1080p 4x MSAA + 2048 shadows on Intel HD 630 still exceeds `16.67 ms` even after skipping G-buffer MRT, drawing sky last, zero midday point lights, and lossless shader tightening, we will surface a concise options sheet on dert (never silently lowering quality preset without owner sign-off!).
- **5,000-party pack export parity:** Until Stage P1 lifts loader caps, `export-big-pack` clamps to pre-P1 limits and is explicitly classified as a pre-P1 workload; immediately after Stage P1, `export-big-pack` exports a genuine 1,000-settlement / 5,000-party pack with a real production-loader content digest for Stage P3/P4 client benchmarks.
