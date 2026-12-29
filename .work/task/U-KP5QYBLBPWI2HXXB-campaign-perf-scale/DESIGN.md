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
3. **Debug build by default (`mise-tasks/build/campaign` omits `--release`)** multiplies all CPU work 5–15x during play.
4. **GPU/render waste (`world_scene.pmr`, `world_render.pmr`, `world_shaders.pmr`):** no shader warm-up, static landscape & static buildings re-posed/copied/uploaded via `STREAM_DRAW` every frame at `Detail.Full` with zero frustum culling, unused 4x MSAA G-buffer MRT + 2nd resolve despite `outline_strength == 0.0`, heavy unconditional 9-tap PCF + multi-octave terrain noise shader, and un-debounced MSAA FBO recreation on resize.

### 2. Scaling Walls at 200x200 km / 1,000 Settlements / 5,000 Parties
- **Simulation (`core/campaign_world/`):**
  - Hard caps: `MAX_NAV_CELLS = 65536`, `MAX_TRACKS = 256`, 64-hop `route` cap, `MAX_WAYPOINTS = 32`, loader caps (`parties <= 2000`, `people <= 2000`) & linear `load.pmr` ID resolution, `u64` 64-hostile bitmask truncation (`host.pmr:183-213`).
  - `O(P^2 * G)` `recompute_party_cargo_kg` (`holdings.pmr:166`) scanning all 40k+ lots on every party load/unload.
  - Quadratic AI scans (`nav.pmr:1661-1969`) with no party spatial grid and a global raider AABB; missing `dist^2` early-out in `can_party_see_party`; `O(P)` `check_encounters`; 16x redundant cell costs & unbounded node expansions in NavGrid A*; pathological DDA string-pulling (`1.15x` vs `1.282` arable); redundant graph A* in `run_morning_planner`; `O(|rights|)` scans inside pathfinding; `O(N_oblig)` delivery scan (`sim.pmr:2027`), `O(N_people + W * A)` witness enumeration (`sim.pmr:2319`) & `O(A^2)` `enquire_person`; double-`sqrt` `edge_polyline_point` per minute; `O(Cells * Features * Segs)` `build_nav_grid`; bump-arena leaks in `NavPlanner` heap & `fmt()` event strings.
- **Networking (`core/campaign_net/`, `core/campaign_save/`):**
  - Full-world snapshot is 3.5–8.6 MiB vs `MAX_SNAPSHOT_BYTES = 1 MiB` -> silent drop + infinite 60 Hz encode spin loop + 0 received snapshots; `host.pmr:846` full-world battle-transition preflight wall; `O(H^2)` decode lot dedup (`campaign_save.pmr:960-965`); 128-datagram/frame client drain livelock; `transport.pmr:1191` ACKing reassembly before mirror application; 32 MiB `snap_arena` OOM.
- **3D Client & UI (`campaign_client/`):**
  - `pad_party_slots` (`world_scene.pmr:1604-1627`) pads up to `5,000 * 6 = 30,000` dummy actors at `Detail.Full`; zero frustum culling & zero LOD produces 600k–1.4M blocks (OOMs 32 MiB `frame_arena`!); `WorldTerrain.build` does `O(tex_res^2 * segs)` checks at startup; depth-precision z-fighting at wide zoom; `hit_test_*` O(N) & 3x `party_visible_to_seat` per party/frame; 1k+ unculled map plaques; `[N] Reference` / `[J] Ledger` / `Residents` emit thousands of rows hitting `O(K^2)` `seen_ids` in forbidden `client/ui/layout.pmr`.

### Empirical Baseline (Stage P0, `commit 31beaff1`, `agent1@deb19.lan` & `gpc21`)
Captured on `2026-12-29` from exact commit `31beaff1d15d2c8e92262967f7decb9ee1e404bc` (`--release` unless noted; full logs on dert shelf `campaign-spike/evidence/perf-p0-baseline-{deb19,gpc21}.log`; earlier pre-fix exploratory logs archived as `perf-p0-exploratory-contended-{deb19,gpc21}.log`).

> **Host contention & quiet back-to-back protocol:** During P0 capture, `deb19.lan` had **zero competing GPU jobs** (Intel HD 630 GPU pass timings were uncontended, `std < 0.8 ms`), while `agent2` ran 4–5 `./search` CPU workers (`loadavg 6.42–7.49`); `gpc21` had `loadavg 10.34–16.16` and `0%` GPU utilization. Deterministic metrics (digests, `arena_growth`, wire bytes, max datagram size, `selected_lights_max`, frozen frames, jitter) are unaffected by CPU load. The exact `commit 31beaff1` binaries are preserved at `deb19.lan:/home/agent1/scratch/horse-and-sword/campaign-perf/p0-31beaff1/` so Stage P1–P4 verification runs them back-to-back against the optimized binaries once `deb19.lan` reaches `load1 <= 0.30`.

| Benchmark / Metric (`commit 31beaff1`) | `deb19.lan` (i5-7500 / Intel HD 630, `load 6.4–7.5`, GPU idle) | `gpc21` (RTX 3080 Ti, `load 10.3–16.2`, GPU idle) | Pre-declared Target (`STATE.md`) |
|---|---:|---:|---:|
| **`stress-big` (200x200 km, 1k nodes, 2405 curved roads, 5k parties, 10 non-mutated days, bit-identical `digest=7934786766647381039`)** | | | |
| `build_nav_grid_ms` / `build_world_ms` | `45.920 / 94.639 ms` | `25.401 / 59.934 ms` | `nav_grid <= 500 ms` |
| `full_day_ms` (00:00->24:00) p50 / p99 (10 samples) | `2,332.4 / 3,456.2 ms` | `1,512.2 / 2,040.4 ms` | `p99 <= 25.0 ms` |
| `scheduled_0600_tick_ms` p50 / p99 (10 samples) | `69.95 / 89.57 ms` | `48.21 / 70.36 ms` | — |
| `frame_1x_ms` (24h fresh sweep, 7200f) p99 / max | `3.540 / 72.118 ms` | `3.433 / 53.960 ms` | `p99 <= 0.5 / max <= 4.0 ms` |
| `frame_4x_ms` (24h fresh sweep, 1800f) p99 / max | `4.025 / 73.962 ms` | `4.344 / 55.198 ms` | `p99 <= 1.0 / max <= 4.0 ms` |
| `frame_12x_ms` (24h fresh sweep, 600f) p99 / max | `10.516 / 75.456 ms` | `7.047 / 56.784 ms` | `p99 <= 2.0 / max <= 4.0 ms` |
| `arena_growth_bytes_per_day` / `active_tracks` (`hits/checks`) | **`207,147 B/day`** / `256` (`3300/25600`) | **`207,147 B/day`** / `256` (`3300/25600`) | **`0 B/day`** |
| **`bench-net` (Real Loopback UDP, Socket-Boundary Counters)** | | | |
| Vale 1x raw UDP mean / peak (`max_dgram`) | `1,019.7 / 1,156.9 Kbps` (`1064 B`) | `1,019.7 / 1,156.9 Kbps` (`1064 B`) | `<= 1500 / 3000 Kbps`, `<= 1232 B` (at 5k!) |
| Vale 1x `host_encode_ms` p99 / `client_decode_ms` p99 | `0.072 / 0.739 ms` | `0.086 / 0.435 ms` | `enc <= 1.0 / apply <= 0.5 ms` (at 5k!) |
| Vale 1x motion frozen / jitter (`speed_ratio=1.000`) | **`122 / 299`, `6.000x` (OVER)** | **`122 / 299`, `6.000x` (OVER)** | **`0` frozen, `<= 1.5x`** |
| Vale 6x motion frozen / jitter / `step_max` | **`212 / 299`, `INF` (FAIL), `176.65 m`** | **`212 / 299`, `INF` (FAIL), `176.65 m`** | **`0` frozen, `<= 1.5x`** |
| Big 1000x5000 1x initial snap / `snaps_received` | **`3,513,617 B > 1 MiB` (`0` recv!)** | **`3,513,617 B > 1 MiB` (`0` recv!)** | `<= 1232 B/pkt`, full recv |
| Big 1000x5000 1x `host_encode_ms` p99 / `host_step_ms` p99 | `16.288 / 29.794 ms` | `14.104 / 23.093 ms` | `enc p99 <= 1.0 ms` |
| **`campaign --bench` (Vale 1920x1080, 4x MSAA, 2048 shadow, real `follow_party` + hover)** | | | |
| Vale 1x Release `startup total_usable_ms` (`terrain`/`gl_open`/`1st_f`) | `1,401.9 ms` (`445.9 / 849.0 / 29.3`) | `2,881.0 ms` (`279.5 / 2557.0 / 5.9`) | `<= 1,500 ms` (on 1k/5k!) |
| Vale 1x Release `frame_cpu_ms` p50 / p99 / max | `0.842 / 7.030 / 7.516 ms` | `0.816 / 2.868 / 4.169 ms` | `deb19 p99 <= 4.0 / max <= 8.0 ms` |
| Vale 1x Release `wall_frame_ms` p50 / p99 (`gpu_wait` p50) | **`46.18 / 51.69 ms`** (`44.94 ms`) | `2.96 / 5.23 ms` (`2.06 ms`) | `deb19 <= 16.67 ms` (60 Hz) |
| Vale 1x Release `gpu_total_ms` p50 / p99 (`gl_errors=0`) | **`46.19 / 47.07 ms`** (Intel HD 630) | `2.90 / 3.13 ms` (RTX 3080 Ti) | `deb19 <= 16.67 ms`, `gpc21 <= 2.0 ms` |
| Vale 1x Release 7-pass GPU p50 (`shadow/sky/ground/blocks/water/resolve/ui`) | **`0.42 / 2.54 / 28.18 / 9.72 / 0.46 / 4.48 / 0.26 ms`** | `0.08 / 0.14 / 0.67 / 0.30 / 1.50 / 0.20 / 0.01 ms` | Profile-guided cuts in P3 |
| Vale 1x Release `selected_lights_max` / `emitters_max` / `hover_checks` | **`16` / `16`** (at 07:00!) / `120` | **`16` / `16`** / `300` | `0` lights at midday |
| Vale 1x Release `motion` & `cam_step` frozen / jitter | **`46 / 119`, `6.000x` (OVER)** | **`124 / 299`, `6.000x` (OVER)** | **`0` frozen, `<= 1.5x`** |
| Vale 6x Release `motion` & `cam_step` frozen / jitter / `step_max` | **`84 / 119`, `INF` (FAIL), `166.71 m`** | **`212 / 299`, `INF` (FAIL), `191.71 m`** | **`0` frozen, `<= 1.5x`** |
| Vale 1x Debug `startup total_usable_ms` / `frame_cpu` p99 (`net_pump` p99) | `1,869.4 ms` / `7.772 ms` (`2.798 ms`) | `5,585.9 ms` / `8.620 ms` (`3.510 ms`) | `run:campaign` uses `--release` |

**Key empirical findings from 7-pass GPU profiling:**
1. **Intel HD Graphics 630 (`deb19.lan`, uncontended GPU):** `gpu_total_ms = 46.19 ms` (~21.6 FPS), with **82% of GPU time in `ground` (`28.18 ms`) + `blocks` (`9.72 ms`)**, `9.7%` in `resolve_post` (`4.48 ms` double 4x MSAA RGBA16F resolve), and `5.5%` in `sky` (`2.54 ms` drawn BEFORE opaque terrain without early-Z!). All 16 lights are selected (`selected_lights_max = 16`). Drawing sky LAST with `GL_LEQUAL`, removing unused `gbuf` MRT + 2nd MSAA resolve when `outline_strength <= 0`, eliminating daytime point-light shading, frustum-culling static chunks + tiered dynamic parties, and optimizing `CAMPAIGN_GROUND_FRAG` (hardware/4-tap PCF + distance-gated noise octaves) directly attack >90% of Intel HD 630's GPU time!
2. **RTX 3080 Ti (`gpc21`):** `gpu_water_ms = 1.50 ms` (52% of total GPU time!) correlates directly with per-attachment `glColorMaski(1, 0)` on the 4x MSAA MRT FBO + `discard`; removing unused `gbuf` MRT eliminates `glColorMaski(1, ...)` completely!

---

## Approach

### Stage P1 — Simulation Overhaul & Save v4 (`core/campaign_world/`, `core/campaign_save/`)
Authoritative layout changes and `SAVE_VERSION = 4` ship **together in Stage P1** so save/resume compatibility never breaks silently.

1. **Lift hard scaling caps & index loader (`load.pmr`, `campaign_world.pmr`, `campaign_save.pmr`):**
   - Raise loader caps cleanly for 10k+ scale (nodes, edges, people, households, offices, parties) and replace linear `find_id_in_*` (`load.pmr:130-148`) with O(1) string hash tables during pack load.
   - Increase `MAX_NAV_CELLS` to `262144` (supporting `512x512` at `~0.4 km` cells across 200x200 km), `MAX_ROUTE_HOPS = 256`, `MAX_WAYPOINTS = 64`.
   - **Size `MAX_TRACKS` from gameplay retention:** at `track_interval_km = 0.6`, 5,000 parties moving ~15 km/day (~0.625 km/h) with 12h TTL (`720 min`) generate `~5,000 * (7.5 / 0.6) ~= 62,500` tracks if every party moves constantly, or ~12,500–16,384 under realistic ~20–25% active outdoor mover density. Size `MAX_TRACKS = 16384` (compact ring buffer, ~1.2 MiB, deterministic FIFO eviction on overwrite that removes the overwritten slot from `TrackSpatialGrid` before inserting the new track — verified by overwrite unit test!).
   - **Unbounded hostile identity tracking (`core/campaign_net/host.pmr`):** replace the 64-bit `sighted_hostile_mask` with a dynamic sorted/hashed hostile identity set (`Array[int]` / dynamic bitset sized to `world.parties.len()`) so one hostile leaving while another enters ALWAYS triggers FF cancellation even beyond party index 63.
   - **Add `prev_heading_rad: f64` to `PartyState`**, include it in `digest.pmr`, and bump **`SAVE_VERSION = 4`** in `core/campaign_save/campaign_save.pmr` (supporting `prev_heading_rad`, variable `MAX_TRACKS`, `MAX_ROUTE_HOPS = 256`, `MAX_WAYPOINTS = 64`, and replacing the `O(H^2)` lot dedup + `O(E^2)` encounter dedup in `decode_world` with O(1) open-addressed hash tables!).

2. **Bit-Exact O(`good_count`) Cargo & Canonical O(1) Holdings Index (`holdings.pmr`):**
   - **Preserve canonical `world.holdings` order verbatim** (never recycle/shuffle non-aftermath slot order, keeping `digest.pmr` and save/resume bit-identical; `compact_aftermath_lots` continues cleaning zero aftermath lots and rebuilding indices deterministically).
   - **O(1) lookup for ALL lot kinds:** add a compact open-addressed hash table `lot_hash` keyed by `(owner_kind, owner_id, custodian_kind, custodian_id, good_id) -> lot_idx` (rebuilt in `rebuild_holding_caches`, updated on `add_stock` / `compact_aftermath_lots`), keeping fast direct-array paths for `(Settlement, Settlement)` and `(Party, Party)`.
   - **Bit-exact O(`good_count`) `recompute_party_cargo_kg`:** maintain exact integer `party_custody_good_qty: Array[int]` indexed `[party_id * good_count + good_id]` across ALL holdings in party custody irrespective of owner (`add_stock`, `consume_free_stock`, `transfer_stock_atomic`, `settle_reserved_stock_atomic`, including same-custodian owner changes where net delta is 0!). `recompute_party_cargo_kg(party_id)` computes the `f64` sum in canonical `g = 0..good_count-1` order from `party_custody_good_qty` — identically in both live play AND `rebuild_holding_caches`! Result: O(`good_count`) = ~6 ops instead of 40,000, with **zero IEEE-754 floating-point drift** between live runs and save->resume runs (Gate B).

3. **Uniform 2D Spatial Grids (`PartySpatialGrid`, `TrackSpatialGrid`):**
   - Flat CSR/counting-sort grid over outdoor alive parties, refreshed deterministically in ascending party order with zero steady-state allocations.
   - `can_party_see_party` checks `dx^2 + dy^2 <= max_possible_sight_km^2` FIRST before any skill or `nav_terrain_at` call, while preserving docked co-location (`at_settlement >= 0`), active encounter exceptions, and post-movement visibility identically.
   - `step_party_ai`, `check_encounters`, and host hostile sighting query only grid cells within radius, collecting candidate party IDs in **canonical ascending order** so tie-breaking on equal-distance candidates is 100% identical to linear scan!
   - `TrackSpatialGrid` indexes active tracks by cell with clean eviction on ring overwrite so `can_party_see_track` checks only nearby cells.

4. **Fast Pathfinding, Road Kinematics, Exact 06:00 Economy & Zero Leaks (`nav.pmr`, `sim.pmr`, `actions.pmr`):**
   - **Precomputed road arc-lengths (`edge_arc_lens`):** computed once at `World.create`, turning `edge_polyline_point` into O(log W_seg) with zero `sqrt` calls per minute.
   - **Exact supplier edge-sequence reuse in `run_morning_planner`:** rather than blindly reusing a 1st intermediate node (which could diverge on tolls, rights, or parallel edges), `find_cheapest_supplier` evaluates the exact party-eligible edge traversal cost and records the exact validated `(edge_0, edge_1)` sequence matching the same feasibility/toll/right rules, verified via differential tests against full graph A* on overlapping passage rights, tolls, and parallel roads!
   - **No 06:00 time-slicing:** keep exact 06:00 morning planner semantics untouched so all Gate A counterfactuals remain exact; optimize 06:00 directly via O(1) cargo, O(1) rights index, exact supplier path recording, and active-only lists.
   - **O(1) active passage-rights index** keyed by `(holder_person, scope, target_id)` (handling overlapping multiple rights with differing expiry timestamps cleanly by tracking max active `expires_at_min` or compact per-holder bucket!).
   - **Fast `NavGrid` A\* & Safe Monotone DDA String-Pulling:**
     - Cache `load_need` once per search; evaluate each orthogonal/diagonal neighbor cell cost once (passing orthogonal passability booleans into diagonal corner checks instead of recomputing 16x); pre-size binary heap with `.clear()` (zero arena growth!).
     - Bounded deterministic node-expansion cap (`MAX_NAV_EXPANSIONS`, e.g. `16384`): return an explicit `NavPathResult { status: Arrived | Partial | Blocked, ... }`. When `Partial`, follow the best closest-to-goal strictly-progressing path (verifying `best_dist < start_dist` and NEVER bypassing water, corner, portal, permission, or load checks), scheduling a replan on reaching the partial endpoint; if no progress exists, return `Blocked` cleanly.
     - Replace the pathological `1.15x` off-road graze rejection in `nav_segment_clear` with an exact monotone cell-walk (checking every crossed cell along the segment with proper road-corridor tolerance and strict water/portal/permission checks — NO false-monotonic binary search!).
   - **AABB-culled `build_nav_grid`:** expand each feature's bounding box by `radius_km` (plus `0.9 km` riverbank margin for rivers) and preserve exact feature overlap/overwrite order.
   - **Canonical ascending-order active-movers list:** rebuild or maintain active outdoor movers + parties needing idle `prev_x/prev_y` sync (explicitly resetting `prev_x = x, prev_y = y, prev_heading = heading` on transition to idle/docked/cooldown per `sim.pmr:1190-1210`!), use `world.node_grid` in `nearest_domestic_settlement`, use scalar `party_speed_km_day` in hot movement, and use `reprice_node(node_id)` on single-node player trades.
   - **Indexed schedules, obligations, witnesses & bounded chronicle:**
     - Maintain active-only indices for `offers`, `rights`, `obligations` (plus per-offer / per-target-node open-obligation lookup eliminating `sim.pmr:2027` linear scan), per-node resident person index (eliminating `sim.pmr:2319` full-world people scan for witnesses!), and per-person `accounts` index (eliminating `O(A^2)` in `enquire_person`).
     - Replace `fmt(world.allocator, ...)` chronicle allocations with fixed inline `FixedText` ring buffer, and audit growing occurrence/encounter/account/receipt retention so steady-state simulation allocates **0 B/day** in `world.allocator` (separately distinguishing retained gameplay events from allocator leaks!).
   - **Differential test suite:** prove bit-exact or invariant-exact parity across save -> resume -> continue, equal-distance AI ties, overlapping passage rights, parallel roads, simultaneous arrivals, and track ring overwrite!

---

### Stage P2 — Wire Replication (`NET_VERSION = 4`), Persistent Client Mirror & Smooth Motion (`core/campaign_net/`, `campaign_server/`, `campaign_client/{battle_mode,map_view,main}.pmr`, `mise-tasks/`)

1. **Per-Seat Filtered Baseline & Reliable Convergence Protocol (`NET_VERSION = 4`, `HOST_SNAP_VERSION = 4`):**
   - **Authoritative host invariant:** host keeps the full authoritative `cw::World` (exact `state_digest` invariant preserved for sim, save/resume, and 60 Hz vs 15 Hz step-size invariance).
   - **Per-seat privacy projection (`project_world_for_seat(host.world, seat)`):**
     - NEVER serializes hidden parties outside the seat's visibility (`can_party_see_party` + player party + active encounter opponent), other seats' `last_heard` / `pins` / private offers / private battle keys, or covert `private_terms` on occurrences unless that seat's person holds an account with `knows_private_terms == true`!
   - **Channel 1 — One-Time / Resync Filtered Baseline (`S2C_BaselineChunk`):**
     - Tagged with monotonic `baseline_epoch: u32`, `total_chunks: u16`, `chunk_index: u16`, `chunk_payload <= 1100 B` (total UDP datagram strictly `<= 1200 B`).
     - Client sends selective missing-chunk NACK/ACK (`C2S_BaselineAck { baseline_epoch, contiguous_chunk, missing_bitmap }`) so a single lost chunk never restarts a 50-chunk baseline!
     - Server buffers/queues state deltas starting at `baseline_start_rev` while baseline streams; once all chunks arrive and pass CRC/length validation, client atomically installs the baseline into its **single persistent client mirror `World`** (constructing `NavGrid`, `Graph`, `NodeSpatialGrid` **EXACTLY ONCE per session** — never rebuilt per tick!) and applies queued state deltas with `rev > baseline_start_rev` in strict order!
     - A baseline assembled for an older `baseline_epoch` is discarded; installing a fresh baseline clears stale motion buffers and resets the dedicated mirror string/variable arena cleanly.
   - **Channel 2 — Reliable Versioned State Operations (`S2C_StateDelta`):**
     - Carries monotonic `state_rev: u32`, `base_rev: u32`, `baseline_epoch: u32`, and deterministic compact state ops: clock/weather/water/visibility changes, **explicit party AoI enter / update / tombstone (AoI exit, dock, death, disappearance)**, player roster/cargo/silver/waypoints changes, docked settlement market/residents/recruit-pool/offers changes, edge flood/toll/closure changes, newly visible tracks & track expiries, active encounter / aftermath changes, new chronicle/receipts, and seat-private journal/pins/rights/obligations/last_heard updates.
     - **Explicit Application ACK (fixing `transport.pmr:1191`):** client sends `C2S_StateAck { baseline_epoch, applied_state_rev }` **ONLY AFTER** `apply_state_delta` succeeds on the client mirror (never on raw reassembly!).
     - Server retains a bounded per-seat dirty/retransmit state (tracking each entity's `dirty_rev` and each seat's `acked_state_rev` + currently replicated AoI party set!). Every unacked state change (including the final dirty update!) is coalesced and retransmitted until `acked_state_rev >= change_rev`. If a seat falls behind the bounded delta history window or reconnects with a stale `baseline_epoch`, server cleanly triggers a fresh `baseline_epoch` resync!
     - All state ops are **idempotent** under duplicate delivery and strictly ordered by `state_rev` (out-of-order packets with `rev > applied_rev + 1` are ignored/NACKed via `acked_state_rev` so no gap is ever silently skipped).
     - **Memory ownership:** mirror strings/variable records live in fixed-capacity `FixedText` or dedicated mirror ring buffers (zero per-tick arena growth, zero dangling slices on record replacement!).
   - **Channel 3 — Replaceable 20 Hz Quantized Motion Frames (`S2C_MotionFrame`):**
     - Unreliable, replaceable UDP datagrams (`<= 1200 B` each, max `SNAPSHOT_BURST_MOST` datagrams per tick) carrying `baseline_epoch`, `motion_seq`, `host_real_s`, `host_sim_min_f64`, `sim_speed_mult`, `world_motion_epoch`, and quantized party transforms (`party_id: u16`, `tier: u8`, `motion_epoch: u8`, `x_q24: u32`, `y_q24: u32`, `heading_q12: u16`, `flags: u8` -> ~15 B/party, ~70 parties per 1,100 B packet!).
     - **AoI + Near/Far Tiering:** server queries `PartySpatialGrid` for parties visible to the seat; near parties (closest/player/encounter) update every 20 Hz tick (`50 ms`), while large visible sets apply round-robin far-tier pacing (`10 Hz` / `5 Hz`) keeping per-seat raw UDP wire rate `<= 1.5 Mbit/s` mean / `<= 3.0 Mbit/s` peak and `max_datagram_bytes <= 1232 B`.
     - Dropping a motion packet NEVER drops authoritative state (state lives strictly on Channel 2!).
   - **Channel 4 — Reliable Generation-Bound Battle Transitions (`S2C_BattleTransition` + `S2C_BattleInvite`):**
     - Replaces `host.pmr:846`'s full-world snapshot preflight with a dedicated, generation-bound `S2C_BattleTransition` (carries `host_incarnation`, `battle_gen`, `phase`, masks, `verdict_hint`, and chunked reliable `BattleSpec` when `has_spec`, preflighted against a generous `MAX_BATTLE_SPEC_BYTES` budget — NOT constrained by full-world size!).
     - Preserves Stage 6B guarantees verbatim: Idle pre-battle checkpoint BEFORE entering `Preparing`, rollback on preflight/checkpoint failure, private directed `S2C_BattleInvite` with `C2S_InviteAck`, and `C2S_TransitionAck` sent ONLY AFTER client mirror commits the transition!
   - **Lifecycle, Session & Gate B Invariants:**
     - Maintain `host_incarnation`, `session_token`, wrap-safe 32-bit sequence math, stale-packet rejection, and clean mirror reset on reconnect/incarnation change.
     - Retain exact authoritative host `state_digest` tests (60 Hz vs 15 Hz, save/resume) AND add canonical **`seat_projection_digest(world, seat)`** equality tests proving the client mirror matches `project_world_for_seat(host.world, seat)` under: final-dirty-update packet drop, packet duplication/reordering, baseline interruption, AoI leave/re-entry, reconnect at every `BattlePhase`, and two seats with distinct private data (plus raw wire-byte inspection proving zero private data leakage!).
   - **Standalone `campaign-server` pacing & release play task:**
     - Fix `campaign-server` IEEE-754 broadcast drift (exact integer 3-tick @ 60 Hz = `50.000 ms` = 20 Hz) and adopt `core/net/pace::Pacer`.
     - Keep `CampaignServerNet` in-process for solo loopback (respecting `L-YIIHWFQG5A7WSGL2`), using the exact same UDP protocol as co-op (`D-Y2CTB5SOQUWWXMAL`).
     - Add `mise-tasks/build/campaign-release` writing to a **distinct release binary path** (`$HAS_BUILD/bin/campaign-release`) separate from debug (`$HAS_BUILD/bin/campaign`) so task caching never confuses debug/release binaries, wire `mise-tasks/run/campaign` to run the release binary, and run `--smoke-live-battle` on BOTH debug and release!

2. **Monotonic Continuous Motion Time Model & Smooth Damped Camera (`host.pmr`, `map_view.pmr`, `main.pmr`):**
   - **Step-size-independent 20 Hz host sampling:**
     - Keep authoritative discrete 1-minute sim intact (`CLOCK_SUBTICKS_PER_SEC = 3600`).
     - Advance host time along an exact integer subtick timeline (`50 ms = 180 subticks`). Whenever a host step (whether 60 Hz or 15 Hz!) crosses one or more 180-subtick boundaries, advance the simulation up to each exact boundary and sample `lerp(prev_pos, cur_pos, boundary_phase)` and `lerp_angle(prev_heading, heading, boundary_phase)` AT THAT EXACT BOUNDARY (not retroactively from the end of a coarse 15 Hz or 12x step!).
     - At 1x (`120 s/day`), each 50 ms boundary advances `0.600 min` uniformly; at 6x, `3.600 min` uniformly; at 12x, `7.200 min` uniformly — **zero beat frequency**!
   - **Explicit discontinuity handling (`motion_epoch`):**
     - Increment a party's `motion_epoch` (or world `world_motion_epoch`) on ANY discontinuity: pause/resume, FF speed change, arrival/stop, encounter open/close, battle enter/exit, dock/undock, teleport/respawn, or baseline resync/reconnect.
     - Presentation state stays strictly separate from authoritative simulation (`ClientPartySmooth` ring buffer on client: 6 samples, indexed by `party_idx`, zero per-tick allocations).
   - **Client Playout Buffer & Damped Follow Camera:**
     - Client tracks a smooth monotonic `render_host_s` trailing `latest_host_real_s` by `90 ms` (~1.8× nominal 50 ms near-tier interval, absorbing jitter without draining!), adapting cleanly per tier for far-tier parties, freezing cleanly during pause/encounter/aftermath, and reseeding immediately whenever `motion_epoch` changes (eliminating overshoot across stops, docks, or teleports!).
     - Under packet loss, extrapolate along last velocity for at most `100 ms` then hold smoothly (and gently blend over `100 ms` upon next sample receipt). Interpolate `heading_rad` via shortest-arc angle lerp.
     - Smooth exponential-damped `follow_party` camera (`alpha = 1 - exp(-k * dt_s)`, `k ~= 16.0`), updating camera input BEFORE hover hit-testing (zero 1-frame lag!).
     - Verify actual displayed party & camera displacement at 60/120/144 Hz and variable frame intervals across 1x/4x/6x/12x, speed transitions, stops, and packet loss!

---

### Stage P3 — 3D Terrain, Static Chunk VBOs, M2-Safe Per-Actor Tiered Posing & Profiled GPU Optimization (`campaign_client/world_{geom,scene,render,shaders}.pmr`)

1. **Conservative `WorldTerrain` Acceleration & Precision (`world_geom.pmr`):**
   - Spatially grid road segments, terrain features (expanded by `radius_km` + riverbank margin, preserving original overlap/tie order and inserting long segments into every crossed tile!), and nodes during `WorldTerrain.build`.
   - Spatial bridge grid so `walk_surface_y` is O(1).
   - Scale BOTH `near_m` AND `far_m` dynamically from camera zoom/pitch (`near_m = max(2.0, zoom_dist_m * 0.015)`, `far_m = min(max_world_diag, max(2400.0, zoom_dist_m * 14.0))`) so 24-bit depth ratio stays `< 500` at close zoom AND wide zoom without clipping scenic rim!
   - Coarse-to-fine adaptive `raycast_ground_km` (ray-AABB + conservative step bound + binary refinement), validated differentially against the brute-force reference at grazing angles and narrow ridges!
   - Spatially chunked indexed terrain tiles (frustum-culled per frame) + scaled road/biome data texture (`1024`–`2048` for big maps). Compute `CamFrame` once per frame.

2. **M2-Safe Per-Actor Tiered Posing + Static Chunk VBOs + Conservative Shadow Culling (`world_scene.pmr`, `world_render.pmr`):**
   - **Zero edits to forbidden `client/pose.pmr`!**
   - **Kill `pad_party_slots` cleanly:** pose each frustum-visible dynamic actor **one at a time** (1-element slice `[actor.view]`) via `pose::pose(rig, single_view, none, eye, pose::Detail.Tiered, &flat, time_s + stable_phase_s, ..., frame = some(sight))`:
     - Consumes the EXACT `posed.blocks` and `posed.emitters` returned for that actor (exact accounting for `Detail.Tiered`, culled actors, mixed tiers, and reordered batches!).
     - Because `index == 0` for every single-actor call, an actor's pose NEVER shifts when other parties enter/leave view!
     - Right inside the existing per-block transform loop (`world_scene.pmr:580-615`), compute `stable_hash = faces::mix_agent_hash(actor.view.agent)` and re-stamp `inst.colour` tint byte (bits 24..31), `inst.meta` seed byte (bits 8..15), `inst.meta` face/coat tile byte (bits 16..23 via `faces::pick_tile` from the pack's `face_pool`/`coat_pool` for Face/Hair/Horse surface codes), `inst.meta` part-id byte, and `emit.id`, giving every party unique, 100% visibility-invariant faces, horse coats, tints, and idle phases!
     - Beyond far zoom/distance, emit ultra-compact 2–4 block heraldic pennants/markers instead of full riders.
     - Prove via automated unit + visual tests that an unchanged party's exact `pose::Instance` blocks do not change when unrelated parties enter/leave view!
   - **Spatial Static Chunks (`STATIC_DRAW` VBO):** bake static landscape props AND static settlement buildings (2-tier close/far static chunks; window glow & wind sway are GPU-animated!) ONCE at load into a 2D chunk grid inside ONE shared `STATIC_DRAW` instance VBO. Each frame, frustum-cull chunks for main pass AND cull against the **shadow orthographic frustum** (NOT the camera frustum, so off-screen shadow casters still cast visible shadows into view!) — zero static CPU copy, zero static re-posing, zero static PCIe upload per frame!

3. **Data-Driven GPU & Intel HD 630 Optimization (`world_render.pmr`, `world_shaders.pmr`):**
   - **Profile first (P0 7-pass GPU breakdown):** Intel HD 630 baseline (`46.19 ms` total: `ground 28.18 ms`, `blocks 9.72 ms`, `resolve_post 4.48 ms`, `sky 2.54 ms`, `water 0.46 ms`, `shadow 0.42 ms`, `ui 0.26 ms`) and RTX 3080 Ti baseline (`2.90 ms` total, `water 1.50 ms` via MRT `glColorMaski(1, 0)`) directly guide our cuts:
   - Draw sky **LAST** at far depth (`z = 1.0`, `GL_LEQUAL`, depth write off) after opaque terrain + blocks so early-Z rejects ~85–90% of sky pixels (`sky 2.54 ms -> ~0.3 ms`, 100% visually identical!).
   - Skip `gbuf` MRT attachment write, `glColorMaski(1, ...)`, and second MSAA `glBlitFramebuffer` when `preset.outline_strength <= 0.001` (verifying `POST_FRAG` gbuf reads and FBO completeness in both paths!).
   - Gate emitter brightness with `frame_atmo.local_light_gain` / dusk threshold so `selected_lights == 0` during bright daytime, AND spatially cull emitters to camera bounds before `atmosphere::select_lights`.
   - Test & validate `CAMPAIGN_GROUND_FRAG` cuts independently on Intel HD 630 (distance-gated high-frequency noise octaves, rotated 4-tap / hardware `sampler2DShadow` PCF, tightened visible-frustum shadow coverage) — keeping the exact `gritty_lowfi` aesthetic intact (any MSAA/shadow quality trade-off requires owner sign-off via dert!).
   - Compare `SDL_VIDEO_DRIVER=offscreen` vs presented swapchain behavior on `deb19.lan` where possible, warm up shaders in `WorldRenderer.open`, add 100 ms debounced resize, `gl::flush()`, and minimized-window sleep.

---

### Stage P4 — UI Overlays, Spatial Hit-Testing & Modal Virtualization (`campaign_client/{map_view,panels,main}.pmr`)
Zero edits to forbidden `client/ui/{layout,draw}.pmr`!
1. **Single visibility pass & O(1) indexed hit-testing:** compute visible on-screen settlements, parties, tracks, and crossings once per frame via spatial grid camera AABB queries; reuse for 3D scene synthesis, plaques, AND hover/click hit-testing (preserving exact nearest-hit, priority, and unlabelled-entity selection!).
2. **Zoom-aware decluttered plaque budget:** prioritize player party, hovered/selected, active encounter/target, major/nearby settlements, closest visible hostiles; screen-space occupancy grid drops overlapping low-priority plaques cleanly (`<= 64–96` plaques) while keeping unlabelled entities selectable.
3. **Pagination / virtualization BEFORE formatting & nested scans in `panels.pmr`:** paginate `[N] Reference` (Settlements, Roads, People, Offices), `[J] Ledger` (Pins, Rights, Obligations, Accounts), and Settlement `Residents` / `Offers` tabs to ~25 rows/page BEFORE formatting strings, running per-row office/account lookups, or emitting UI boxes, plus per-node resident index and O(1) account dedup. Verify via `--bench-panel` + dense-cluster, label-overlap, page-change, disappearing-row, and stale-click unit tests!

## Alternatives considered
1. **Running loopback `CampaignServerNet` on a background thread:** Rejected (`L-YIIHWFQG5A7WSGL2`: Pomar spawned threads cannot call `#alloc`). Keeping loopback in-process with `< 0.05 ms` (Vale) / `< 1.0 ms` (5k) delta encode/apply preserves identical solo/co-op UDP architecture (`D-Y2CTB5SOQUWWXMAL`) and clean battle switching.
2. **Compressed full-world snapshots:** Rejected; still megabytes per tick and forces full decode. Separated filtered baseline + reliable state-rev deltas + 20 Hz quantized motion mirrors battle's proven architecture (`D-HIF5COZLUTITDA4D`).
3. **Time-slicing 06:00 morning economy across multiple simulation minutes:** Rejected for Stage P1 because interleaving events would alter exact Gate A counterfactual semantics; optimize exact 06:00 directly first (and only ever consider semantics changes with an explicit owner decision).
4. **Editing protected `client/pose.pmr` or `client/ui/layout.pmr`:** Rejected (forbidden M2 files). Per-actor `pose::pose` + `Instance` re-stamping in `world_scene.pmr` and pre-layout pagination in `panels.pmr` solve both cleanly inside campaign-owned files.

## Risks & open questions
- **Intel HD 630 1080p headroom at 4x MSAA:** Once the quiet 7-pass GPU breakdown is captured in P0, if 1080p 4x MSAA + 2048 shadows on Intel HD 630 still exceeds `16.67 ms` even after skipping G-buffer MRT, zero midday point lights, and lossless shader tightening, we will surface a concise options sheet on dert (never silently lowering quality preset without owner sign-off!).
- **5,000-party pack export parity:** Until Stage P1 lifts loader caps, `export-big-pack` clamps to pre-P1 limits and is explicitly classified as a pre-P1 workload; immediately after Stage P1, `export-big-pack` exports a genuine 1,000-settlement / 5,000-party pack with a real content digest loaded through the production loader for Stage P3/P4 client benchmarks.
