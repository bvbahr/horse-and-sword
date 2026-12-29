# Design — Campaign Performance & 5,000-Party Big-Map Scale

## Problem
Owner playtesting on the tiny Vale map (6 settlements, 8 roads, 9 parties) surfaced obvious stuttering even at 1x speed, and the product goal is a large campaign map (200x200 km, 1,000+ settlements, 2,000–5,000+ mobile parties) running smoothly on low-end hardware (`agent1@deb19.lan`, Intel i5-7500).

Three parallel read-only audits across `core/campaign_world/`, `core/campaign_net/`, `core/campaign_save/`, and `campaign_client/` proved two intertwined root-cause sets:

### 1. Why Tiny Vale Stutters Today Even at 1x Speed
1. **Beat-frequency freeze-and-snap + hard camera lock (`map_view.pmr:24-48`, `transport.pmr:13,694`, `main.pmr:2125-2130`):**
   - Vale's campaign minute is `120 / 1440 = 83.33 ms` (12 Hz = 5 frames @ 60 FPS), while the host broadcasts snapshots at `100 ms` (10 Hz = 6 frames; `116.67 ms` on `campaign-server` due to IEEE-754 `6 * (1/60) < 0.10`).
   - `party_visual_pos` interpolates only the single last minute `[prev_x_km, x_km]` and clamps `frac` at `1.0`. Across every 30-frame (500 ms) cycle at 1x, 10 of 30 frames (33%) have ZERO party motion (1->2->3->4 frozen frames), followed by 2x–5x snaps/teleports when 2 minutes advance in one 100 ms snapshot. At 6x FF, parties freeze 5 of 6 frames (83%) and teleport at 10 Hz.
   - `follow_party` copies `vpos` directly to `camera.center` with zero smoothing, turning this into full-screen viewport stutter. `heading_rad` also has no interpolation and arrival/stop snaps instantaneously.
2. **10 Hz synchronous full-world encode + UDP loopback + `World.create()`/`NavGrid` rebuild on the render thread (`battle_mode.pmr:128-183`, `campaign_save.pmr:1395`):**
   - Every 100 ms (and on every input command), the render thread runs `csave::encode_world` + `state_digest` + `fnv1a_bytes`, blasts 14–44 UDP chunks over loopback, reassembles byte-by-byte, and calls `csave::decode_world`, which invokes **`cw::World.create(spec)` from scratch 10 times/second** — rebuilding CSR graph, `NavGrid` (`6,400` cells x 4 features = ~83k segment checks), 371 KiB `NavPlanner`, `NodeSpatialGrid`, 256 `pow()` calls, CEL rule eval, and `reprice_all_nodes`, before overwriting everything, running `O(H^2)` lot dedup, and hashing the entire world again.
3. **Debug build by default (`mise-tasks/build/campaign` omits `--release`)** multiplies all CPU work 5–15x during play.
4. **GPU/render waste (`world_scene.pmr`, `world_render.pmr`, `world_shaders.pmr`):** no shader warm-up, static landscape & static buildings re-posed/copied/uploaded via `STREAM_DRAW` every frame at `Detail.Full` with zero frustum culling, 24 active point lights even at noon due to inflated radii/intensity, unused 4x MSAA G-buffer MRT + resolve despite `outline_strength == 0.0`, and un-debounced MSAA FBO recreation on resize.

### 2. Scaling Walls at 200x200 km / 1,000 Settlements / 5,000 Parties
- **Simulation (`core/campaign_world/`):**
  - Hard caps: `MAX_NAV_CELLS = 65536`, `MAX_TRACKS = 256` (overwritten in <2.8 min at 5k parties), 64-hop `route` cap, `MAX_WAYPOINTS = 32`, loader caps (`parties <= 2000`, `people <= 2000`), `u64` 64-hostile bitmask truncation (`host.pmr:183-213`).
  - `O(P^2 * G)` `recompute_party_cargo_kg` (`holdings.pmr:166`) scanning all 40k+ lots on every party load/unload (already measured 490 ms/day at 5k parties even without wardens/A*/rivers!).
  - Quadratic AI scans (`nav.pmr:1661-1969`) with no party spatial grid and a broken global raider AABB; missing `dist^2` early-out in `can_party_see_party`; `O(P)` `check_encounters`; 16x redundant cell costs & unbounded node expansions in NavGrid A*; pathological DDA string-pulling (`1.15x` vs `1.282` arable -> 630 checks/cell); redundant graph A* in `run_morning_planner` throwing away `find_cheapest_supplier`'s 1–2 hop route; `O(|rights|)` scans inside pathfinding; `O(N_people + W * A)` `record_occurrence` & `O(A^2)` `enquire_person`; double-`sqrt` `edge_polyline_point` per minute; `O(Cells * Features * Segs)` `build_nav_grid`; bump-arena leaks in `NavPlanner` heap & `fmt()` event strings.
- **Networking (`core/campaign_net/`, `core/campaign_save/`):**
  - Full-world snapshot is 6.7–8.6 MiB (`6,833–8,840` chunks) vs `MAX_SNAPSHOT_BYTES = 1 MiB` -> silent drop + infinite 60 Hz encode spin loop + client timeout; `O(H^2)` decode lot dedup (`campaign_save.pmr:960-965`, 200M ops = ~600 ms/snap); 128-datagram/frame client drain livelock; 32 MiB `snap_arena` OOM (~48 MiB needed per world copy).
- **3D Client & UI (`campaign_client/`):**
  - `pad_party_slots` bug (`world_scene.pmr:1604-1627`) poses up to `5,000 * 6 = 30,000` dummy actors at `Detail.Full`; zero frustum culling & zero LOD produces 600k–1.4M blocks (36–84 MB/frame -> immediate 32 MB `frame_arena` OOM!); `WorldTerrain.build` does `262k * 24k = 6.3B` segment checks at startup; 24-bit depth z-fighting (`near=2, far=33264`); `hit_test_*` O(N) & 3x `party_visible_to_seat` per party/frame; 1k+ unculled map plaques; `[N] Reference` / `[J] Ledger` emit thousands of rows hitting `O(K^2)` `seen_ids` in `client/ui/layout.pmr` (which is a forbidden M2 file and must not be edited).

### Empirical Baseline (Stage P0 on `agent1@deb19.lan` & `gpc21`)
Captured on `2026-12-29` before any optimization (`--release` unless noted; full raw logs on dert shelf `campaign-spike/evidence/perf-p0-baseline-{deb19,gpc21}.log`):

> **Contention disclosure (`deb19.lan`):** `deb19.lan` had concurrent `agent2` CPU (`./search oversearch`) and GPU (`./actor_demo bench`) jobs running during P0 capture (`loadavg 4.58 -> 7.23`). Even allowing a ~2x contention factor, every big-map metric is 25x–300x over budget, motion freeze/jitter and snapshot byte counts are 100% deterministic, and Intel HD 630 GPU cost is starkly exposed. All Stage P1–P4 after-measurements will be taken on quiet `deb19.lan` (`load1 <= 0.50`, zero concurrent GPU jobs) and compared apples-to-apples (plus a clean quiet P0 re-check if needed).

| Benchmark / Metric | `deb19.lan` (i5-7500 / Intel HD 630) | `gpc21` (RTX 3080 Ti) | Pre-declared Target |
|---|---:|---:|---:|
| **`stress-big` (200x200 km, 1k nodes, 2405 curved roads, 5k parties, 20 features)** | | | |
| `full_day_ms` p50 / p99 | `7,482.8 / 8,725.8 ms` | — | `p99 <= 25.0 ms` |
| `morning_planner_ms` p50 / p99 | `137.7 / 181.2 ms` | — | — |
| `frame_1x_ms` (23:30->11:30) p99 / max | `7.600 / 199.939 ms` | — | `p99 <= 0.5 / max <= 4.0 ms` |
| `frame_4x_ms` (23:30->23:30) p99 / max | `7.529 / 197.542 ms` | — | `p99 <= 1.0 / max <= 4.0 ms` |
| `frame_12x_ms` (48h) p99 / max | `15.432 / 188.430 ms` | — | `p99 <= 2.0 / max <= 4.0 ms` |
| `arena_growth_bytes_per_day` / `active_tracks` | `23,183 B/day` / `256` (capped!) | — | `0 B/day` |
| **`bench-net` (Real Loopback UDP)** | | | |
| Vale 1x wire mean / peak | `1,044.8 / 1,185.0 Kbps` | `1,066 / 1,185 Kbps` | `<= 1,500 / 3,000 Kbps` (at 5k!) |
| Vale 1x `client_poll_decode_ms` p99 / max | `1.413 / 1.527 ms` | — | `p99 <= 0.5 ms` (at 5k!) |
| Vale 1x motion frozen / jitter ratio | **`122 / 299 (40.8%)`, `6.000x`** | **`50 / 119`, `6.000x`** | **`0` frozen, `<= 1.5x`** |
| Vale 6x motion frozen / `step_max_m` | **`212 / 299 (70.9%)`, `176.65 m`** | **`212 / 299`, `191.71 m`** | **`0` frozen, `<= 1.5x`** |
| Big 1000x5000 1x encoded snap / `snaps_received` | **`3,513,617 B > 1 MiB` (`0` recv!)** | **`3,513,617 B` (`0` recv!)** | `<= 1232 B/pkt`, full recv |
| Big 1000x5000 1x `host_step_ms` p50 / p99 / max | `19.71 / 68.62 / 74.07 ms` | `12.8 / 26.6 ms` | `p99 <= 1.0 ms` |
| **`campaign --bench` (Vale 1920x1080, active march + follow cam)** | | | |
| Vale 1x Release `startup total_ms` (`terrain` / `gl_open`) | `1,450.8 ms` (`516.8 / 873.9`) | `439.9 ms` (`294.0 / 110.9`) | `<= 1,500 ms` (on 1k/5k!) |
| Vale 1x Release `frame_cpu_ms` p50 / p99 / max | `0.881 / 3.079 / 4.624 ms` | `0.440 / 1.499 / 1.771 ms` | `p99 <= 4.0 / max <= 8.0 ms` |
| Vale 1x Release `gpu_ms` p50 / p99 | **`92.25 / 114.19 ms` (Intel HD 630!)** | `1.556 / 1.624 ms` | `gpc21 p99 <= 2.0 ms`; slash HD 630 |
| Vale 1x Release motion frozen / jitter | **`46 / 119 (38.7%)`, `6.000x`** | **`124 / 299 (41.5%)`, `6.000x`** | **`0` frozen, `<= 1.5x`** |
| Vale 6x Release motion frozen / `step_max_m` | **`84 / 119 (70.6%)`, `166.71 m`** | **`212 / 299 (70.9%)`, `191.71 m`** | **`0` frozen, `<= 1.5x`** |
| Vale 1x Debug `startup` / `frame_cpu` p99 (`net_pump` p99) | `2,253 ms` / `8.749 ms` (`6.593 ms`) | `2,944 ms` / `2.205 ms` (`1.673 ms`) | `run:campaign` uses `--release` |

**Major Stage P0 discovery on `deb19.lan` (`Intel HD Graphics 630`):** In addition to the 41%–71% motion freeze/snap stutter and 7.5–8.7 s/day big-map sim wall, the `1920x1080` GPU frame time on Intel HD 630 is **`92.25 ms` (~10.8 FPS)** even on tiny Vale (partly shared with `agent2`'s `actor_demo`, but structurally dominated by 4x MSAA dual-RGBA16F MRT + double MSAA resolve = 133 MB render-target bandwidth, unconditional 9-tap PCF shadows, 4-octave analytical noise + warp on every 1080p terrain pixel, and 16 active point lights at midday). Stage P3 must therefore also trim terrain/shadow/MRT GPU fragment & bandwidth waste cleanly while preserving the `gritty_lowfi` look.

## Approach

### Stage P1 — Simulation Architecture (`core/campaign_world/`)
1. **Lift hard scaling caps:** raise loader limits cleanly (e.g. nodes/edges/people/parties/offices sized for 10k+ scale), increase `MAX_NAV_CELLS` (e.g. `262144` or `524288` with compact cell storage) & `MAX_ROUTE_HOPS = 256` & `MAX_WAYPOINTS = 64`, scale `MAX_TRACKS` (e.g. `4096` ring buffer with `TrackSpatialGrid`), replace 64-bit `sighted_hostile_mask` with unbounded spatial sighting check (tracking exact sighted hostile count / IDs without bitmask truncation).
2. **O(1) Cargo & Holdings Indexing (`holdings.pmr`):**
   - Maintain `PartyState.cargo_kg` incrementally on every `add_stock` / `consume_free_stock` / `transfer_stock_atomic` / `settle_reserved_stock_atomic` mutation (recomputed only on `rebuild_holding_caches` after save load, verified by conservation/parity checks!).
   - Extend lot index beyond `(Settlement, Settlement)` and `(Party, Party)` (e.g. compact open-addressed hash table over `(owner_kind, owner_id, custodian_kind, custodian_id, good_id)` + free-list slot reuse when non-settlement party/aftermath lots drop to `qty == 0 and reserved_qty == 0`) so `find_lot` is O(1) for ALL owners and `world.holdings` never bloats unboundedly.
3. **Uniform 2D Spatial Grids (`PartySpatialGrid`, `TrackSpatialGrid`):**
   - Flat CSR/counting-sort grid over outdoor parties rebuilt/refreshed in `O(P_outdoor)` with zero heap allocations.
   - `step_party_ai` queries only cells within `max_sight_km` around each replanning Raider/Warden/Carter (and skips rebuilding full `active_r` arrays every minute!).
   - `can_party_see_party` checks `dx^2 + dy^2 <= max_possible_sight_km^2` FIRST before any skill or `nav_terrain_at` lookup.
   - `check_encounters` and host hostile sighting query only cells within spotting/contact range of `player_party`.
   - `TrackSpatialGrid` indexes active tracks by cell so `can_party_see_track` checks only nearby cells.
4. **Fast Pathfinding, Road Kinematics & Economy (`nav.pmr`, `sim.pmr`, `actions.pmr`):**
   - Precompute cumulative arc-lengths (`edge_arc_lens`) on every curved road once at load -> `edge_polyline_point` becomes O(log W_seg) with ZERO `sqrt` calls.
   - Reuse the 1-hop / 2-hop path `find_cheapest_supplier` ALREADY found instead of running full graph A* 2,500 times during `run_morning_planner`!
   - Index active passage rights per `(holder_person, edge_id)` (small open-addressed map / per-edge active list) so `has_active_right` is O(1) in pathfinding & supplier matching.
   - Optimize `NavGrid` A*: cache `load_need` once per search, evaluate each neighbor's cell cost once (pass orthogonal passability booleans into diagonal corner checks instead of recomputing 16x), add a deterministic node-expansion cap (returning best closest-to-goal partial path on unreachable/flooded regions instead of exhausting 262k cells), pre-size binary heap with `.clear()` (zero arena growth!).
   - Fix DDA string-pulling (`nav_segment_clear`): bound step stride cleanly and avoid the `1.15x` off-road graze cliff on curved roads (e.g. binary-search / exponential probe along path with proper road-corridor tolerance).
   - AABB-cull `terrain_features` stamping in `build_nav_grid` (`O(Cells * Features * Segs)` -> `O(Area(AABB) * Segs)`).
   - Use `world.node_grid` in `nearest_domestic_settlement` (replacing `O(S)` scan), use scalar `party_speed_km_day` in hot movement loop, maintain an `active_movers` compact list (skipping idle/docked/dead parties in `step_party_movement`), replace `reprice_all_nodes` on single-node player trades with `reprice_node(node_id)`.
   - Maintain active-only lists for `rights`, `offers`, `obligations`, and per-person `accounts` index (eliminating `O(A^2)` in `enquire_person` and `O(People + W * A)` in `record_occurrence`), and replace `fmt(world.allocator, ...)` chronicle leaks with fixed inline `FixedText` ring buffer.
   - Add `prev_heading_rad` to `PartyState` (and Save v4) for smooth angular interpolation.
   - **Morning spike control:** measure after the O(1) cargo/rights/supplier-route fixes first! If 06:00 at 1,000 settlements / 5,000 parties still exceeds our `<= 2.0–4.0 ms` frame-max budget, time-slice daily supply/maintenance deterministically across a short morning window (keeping Gate A conservation & counterfactual invariants intact).

### Stage P2 — Wire Replication, Persistent Client Mirror & Smooth Motion (`core/campaign_net/`, `core/campaign_save/`, `campaign_client/{battle_mode,map_view,main}.pmr`)
1. **Fix `csave::decode_world` (`SAVE_VERSION = 4`):**
   - Replace `O(H^2)` duplicate-lot check (`campaign_save.pmr:960-965`) and `O(E^2)` encounter dedup with O(1) hash-table checks.
   - Support `prev_heading_rad` and scalable `tracks` count in Save v4.
   - Keep `csave` strictly for disk save/resume (never on the 20 Hz live wire!).
2. **Separate Live Wire Protocol from Disk Saves (`NET_VERSION = 4`, `HOST_SNAP_VERSION = 4`):**
   - **One-time Join / Resync Baseline (`S2C_BaselineChunk`):**
     - Sent ONLY on initial join (and when explicitly needed for full resync). Uses compact streaming chunks (`<= 1200 B` safe MTU, `SNAP_CHUNK_BYTES = 1100`, selective/reliable delivery with burst pacing — NO 1 MiB silent drop!).
     - Client decodes baseline ONCE into a **single persistent client mirror `World`** (so `NavGrid`, `Graph`, `NodeSpatialGrid` are constructed **EXACTLY ONCE per session**, NEVER rebuilt per tick!).
   - **20 Hz (`50 ms`) Quantized Delta + Spatial-AoI Snapshots (`S2C_Delta`, `<= 1200 B` self-contained UDP packets):**
     - Mirrors battle's `core/net/snapshot.pmr` (`D-HIF5COZLUTITDA4D`, `L-APLPD2C7ZUNUSSLQ`):
     - **Interest Management (AoI):** Server queries `PartySpatialGrid` to identify parties visible to the seat (`can_party_see_party` + player party + active encounter opponent) — on a 5,000-party big map, typically 5–80 parties! Near parties update every 20 Hz snapshot; if visible set is ever large (e.g. wide-sight/debug), apply near/far round-robin tiering and `SNAPSHOT_BURST_MOST` pacing so per-seat wire rate stays `<= 1.5 Mbit/s` mean / `<= 3.0 Mbit/s` peak and every datagram stays `<= 1200 B`!
     - **Quantized Party Kinematics (16–20 B/party):** host samples exact continuous subtick position `lerp(prev_x, x, phase)` and `lerp_angle(prev_heading, heading, phase)` at the exact 20 Hz snapshot timestamp `host_sim_min_f64` (so 50 ms snapshots advance uniformly by `0.600 min` @ 1x and `3.600 min` @ 6x with ZERO beat frequency!). Sends dirty/visible parties with 24-bit fixed-point `(x, y)` (~0.01 m precision over 200 km!), 12-bit quantized heading, speed/flags/men/wounded/posture/at_settlement/order metadata.
     - **Dirty-Only World & UI State Deltas:** Only serialize changed state: clock/weather/water/visibility (every tick, ~40 B), player party full waypoints/roster/cargo/silver (on change), currently docked settlement market/residents/recruit pools/offers (on change), changed edge flood/toll flags, newly stamped visible tracks, new chronicle/receipts, active encounter/aftermath, and seat journal/pins/rights/obligations/last_heard (dirty-tracked by monotonic revision counters!).
     - **BattlePhase transitions:** Compact pinned transition state packet (fits in 1–2 packets, NEVER fails `SNAPSHOT_TOO_LARGE`, keeps full Stage 6B `host_incarnation` / `battle_gen` / private `S2C_BattleInvite` / `C2S_SnapAck` reliability semantics!).
     - **Standalone `campaign-server` pacing:** Fix the IEEE-754 `6 * (1/60) < 0.10` broadcast cadence bug (exact integer 3-tick @ 60 Hz = `50.000 ms` = 20 Hz!), adopt `core/net/pace::Pacer`, and keep checkpoint saves off the hot path where possible.
     - **Solo loopback fast path:** Keep `CampaignServerNet` in-process (respecting Pomar's `L-YIIHWFQG5A7WSGL2` thread `#alloc` rule for spawning `serve::serve`!) — with sub-millisecond sim + delta encode/apply over loopback UDP, loopback stays 100% identical to co-op (`D-Y2CTB5SOQUWWXMAL`) at `< 0.05 ms` on Vale and `< 1.0 ms` at 5k parties!
3. **Butter-Smooth Client Interpolation & Damped Camera (`map_view.pmr`, `main.pmr`):**
   - Per-party client interpolation ring (`ClientPartySmooth`: last 4 `(host_real_s, x_km, y_km, heading_rad, active)` samples, indexed directly by `party_idx`, zero allocations per tick!).
   - Smooth phase-locked client `render_host_s` trailing host clock by `~66 ms` (matching `D-HIF5COZLUTITDA4D`), freezing cleanly on pause/encounter/aftermath with zero jump, interpolating `(x, y)` linearly and `heading` via shortest-arc angle lerp between bracketing samples `[a, b]` (with short capped extrapolation <= 100 ms only on packet loss).
   - Smooth exponential-damped `follow_party` camera (`1 - exp(-k * dt_s)`), eliminating harsh viewport jumps while keeping responsiveness crisp (`k ~= 14..18`), plus proper ordering so camera input updates BEFORE hover hit-testing (zero 1-frame hover lag!).
4. **Build/Play Defaults (`mise-tasks/`):**
   - Add `mise-tasks/build/campaign-release` (`--release`) and have `mise-tasks/run/campaign` depend on it (so `mise run run:campaign` plays at native optimised speed, matching how real playtesting should feel!), keeping `mise-tasks/build/campaign` for fast debug iteration when desired.

### Stage P3 — 3D Terrain, Static VBO Chunking, Frustum/Shadow Culling, LOD & Shaders (`campaign_client/world_{geom,scene,render,shaders}.pmr`)
1. **`WorldTerrain` Scaling & Precision (`world_geom.pmr`):**
   - Spatial grid acceleration for road segments, terrain features, and nodes during `WorldTerrain.build` (`6.3B` -> `< 2M` checks, `< 300 ms` startup on 1,000 settlements + 2,500 roads!).
   - Spatial bridge grid so `walk_surface_y` is O(1) instead of linear over all bridges.
   - Dynamic `near_m = max(2.0, cam.zoom_dist_m * 0.015)` so 24-bit depth ratio stays `< 500` even at 8 km zoom-out (zero z-fighting!).
   - Coarse-to-fine adaptive `raycast_ground_km` (ray-AABB + distance-adaptive steps + binary refinement: `< 60` samples even on 200 km maps).
   - Indexed terrain mesh (or spatially chunked indexed terrain tiles frustum-culled per frame!) + scale road/biome data texture appropriately (`1024`–`2048` for large worlds) so roads & rivers stay crisp on 200 km maps without blowing vertex count!
   - Compute `CamFrame` ONCE per frame and reuse across all passes.
2. **Eliminate `pad_party_slots` + Static Chunk VBOs + Frustum Culling + `pose::Detail.Tiered` (`world_scene.pmr`, `world_render.pmr`):**
   - **Kill `pad_party_slots`:** pass deterministic per-party visual seed directly instead of padding `idx * 6` inactive dummy actors!
   - **Spatial Static Chunks (`STATIC_DRAW` VBO):** Bake static landscape props AND static settlement buildings (window glow & wind sway are already animated on GPU!) once at load into a 2D chunk grid (`StaticChunk` offset+count ranges inside ONE shared `STATIC_DRAW` instance VBO!). Each frame, frustum-cull chunks against camera frustum (main pass) and shadow ortho box (shadow pass) — **zero CPU copy, zero CPU building re-posing, zero static PCIe upload per frame!** Support 2-tier static settlement chunks (full architecture close/mid + compact silhouette far when zoomed way out).
   - **Dynamic Frustum-Culled + Tiered Parties & Animated Props:** Only pose animated settlement villagers/banners within close LOD range + visible parties inside camera/shadow frustum (using `sight::Sight` + `pose::Detail.Tiered`!). Beyond far zoom/distance, emit ultra-compact 2–4 block heraldic troop pennants/markers instead of 44-block riders! Upload ONLY the small dynamic block array via `gl::buffer_data(STREAM_DRAW)` (or buffer orphan).
3. **Renderer & Shader Efficiency (`world_render.pmr`, `world_shaders.pmr`):**
   - Skip `gbuf` MRT write & second MSAA `glBlitFramebuffer` when `preset.outline_strength <= 0.001` (cuts MSAA VRAM & fragment bandwidth ~40% on integrated GPUs like Intel HD 630!).
   - Fix midday point-light saturation: gate emitter brightness cleanly with `frame_atmo.local_light_gain` / dusk threshold so `point_light_count == 0` at midday, AND spatially cull emitters to camera/view bounds before `atmosphere::select_lights` (`O(visible_emitters)` instead of `O(8000 * 24)`!).
   - Optimize `CAMPAIGN_GROUND_FRAG` and `CAMPAIGN_WATER_FRAG` for integrated GPUs (`Intel HD 630`) without changing the `gritty_lowfi` aesthetic: distance-gate high-frequency `n3`/`n4` noise octaves when `mid_detail`/`hill_detail` are tiny, replace the 9-tap `3x3` PCF loop with a rotated 4-tap PCF kernel (or `sampler2DShadow` hardware PCF!) + single tap outside mid-range, and avoid redundant `vnoise` calls in unused branches.
   - Shader warm-up in `WorldRenderer.open` (zero first-frame compile hitch).
   - 100 ms debounced MSAA FBO resize (matching `client/render.pmr:347-368`), `gl::flush()`, and minimized-window sleep (`hold_hidden`).

### Stage P4 — UI Overlays, Spatial Hit-Testing & Modal Virtualization (`campaign_client/{map_view,panels,main}.pmr`)
Zero edits to forbidden `client/ui/{layout,draw}.pmr`!
1. **Single per-frame visible-party & visible-settlement pass:** compute visible on-screen entities once per frame (with `PartySpatialGrid` / `NodeSpatialGrid` camera AABB query) and reuse for 3D scene synthesis, map plaques, AND hover/click hit-testing (eliminates 3x redundant `party_visible_to_seat` and all `O(P+N+T)` hit-test scans!).
2. **Zoom-aware decluttered plaque budget:** prioritize player party, hovered/selected, active encounter/target, major/nearby settlements, closest visible hostiles; screen-space occupancy grid drops overlapping low-priority plaques cleanly, capping rendered plaques (e.g. `<= 64–96`) so zoomed-out overview on 1,000 settlements stays crisp, readable, and `< 2,500` UI quads!
3. **Virtualized / paginated modal lists in `panels.pmr`:** paginate/window `[N] Reference` (Settlements, Roads, People, Offices), `[J] Ledger` (Pins, Rights, Obligations, Accounts), and Settlement `Residents` tab to render ~25 visible rows per page/window (plus per-node resident index and O(1) account dedup), eliminating the `O(K^2)` `seen_ids` explosion in `client/ui/layout.pmr` completely without touching `client/ui/`.

## Alternatives considered
1. **Running loopback `CampaignServerNet` on a background thread (like battle's `serve::serve`):** Rejected because Pomar spawned threads cannot call `#alloc` (`L-YIIHWFQG5A7WSGL2`), and `CampaignHost` must `#alloc`-spawn `serve::serve` and open UDP sockets on battle transitions. Instead, making host tick + delta encode/apply `< 0.05 ms` (Vale) and `< 1.0 ms` (5k parties) eliminates loopback render-thread stalls completely while preserving identical solo/co-op UDP architecture and clean battle-mode switching.
2. **Sending compressed full-world snapshots instead of delta + AoI:** Rejected. Even 5x zlib compression on an 8.6 MiB big-map world is still 1.7 MiB/snap = 272 Mbps/player at 20 Hz and still forces full deserialization. Quantized delta + AoI mirrors battle's proven `D-HIF5COZLUTITDA4D` / `L-APLPD2C7ZUNUSSLQ` architecture and achieves `< 1.5 Mbit/s` even at 5,000 parties.
3. **Changing authoritative sim from discrete minute steps to variable-dt continuous floats:** Rejected because Gate B requires bit-exact step-size invariance (60 Hz vs 15 Hz) and deterministic save/resume digests. Sampling continuous subtick `lerp(prev, cur, phase)` at 20 Hz on the host + client 66 ms playout interpolation achieves 100% smooth 60–144 FPS motion with ZERO frozen frames while keeping authoritative discrete simulation bit-identical!
4. **Editing `client/ui/layout.pmr` to replace `seen_ids` linear scan with a hash set:** Rejected because `client/ui/{layout,draw}.pmr` are forbidden M2 files. Virtualizing/paginating large lists in `campaign_client/panels.pmr` is also better UX at 1,000–20,000 items (faster layout, faster text shaping, tiny GPU quad buffer) with zero M2 file overlap.

## Risks & open questions
- **Morning 06:00 time-slicing vs Gate A exact timing:** Measure 06:00 morning planner cost after O(1) cargo + O(1) rights + reusing `find_cheapest_supplier` routes first. If it is already `< 1.5 ms` at 1,000 settlements / 5,000 parties, we keep exact 06:00 semantics untouched; if it exceeds budget, time-slice deterministically and verify every Gate A counterfactual & conservation check.
- **Persistent client mirror drift vs full baseline:** Delta replication must maintain strict per-entity revision / ACK tracking (or periodic lightweight reconciliation + full baseline on sequence gap/reconnect) so packet loss over co-op UDP never leaves stale client state; Gate B tests must prove exact convergence under loss and reconnect.
- **Intel HD 630 GPU headroom on `deb19.lan`:** Measure actual `GL_RENDERER` and GPU ms on `deb19.lan` in P0; if 4x MSAA + 2048 shadows exceed 16.67 ms on integrated Intel HD 630, ensure clean quality/MSAA scaling or shader cuts so even low-end iGPUs run smoothly.
