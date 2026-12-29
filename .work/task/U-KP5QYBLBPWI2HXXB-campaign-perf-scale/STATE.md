---
phase: execute
parent: U-GROKONLCXAIQMLC6
owner:
  - BR
  - agy
created: 2026-12-29
success_criteria:
  - 'Tiny Vale (1x and 6x FF, 1920x1080): 0 frozen motion frames during active march (excluding legitimate stops/pauses), visual step jitter ratio <= 1.5x, deb19.lan CPU frame p99 <= 4.0 ms (max <= 8.0 ms), deb19.lan Intel HD 630 GPU p99 <= 16.67 ms (60 Hz target, same gritty_lowfi look; or escalate via dert if preset trade-off needed), gpc21 GPU p99 <= 2.0 ms'
  - 'Big Map Simulation (200x200 km, 1,000 settlements, ~2,500 curved roads, rivers/flood, 5,000 parties incl. active raiders/wardens/fleeing/player, deb19.lan quiet load1 <= 0.30 --release): 24h-crossing frame p99 <= 0.5 ms (1x), <= 1.0 ms (4x), <= 2.0 ms (12x) with max <= 4.0 ms, day p99 <= 25.0 ms (10+ samples), 0 B/day steady-state arena leak, build_nav_grid <= 500 ms'
  - 'Replication & Smoothness (NET_VERSION = 4, 20 Hz quantized motion + reliable state-rev delta + per-seat filtered baseline into persistent client mirror, zero per-tick World.create/NavGrid rebuilds): <= 1.5 Mbit/s mean / <= 3.0 Mbit/s peak per seat (measured at raw UDP socket boundary incl. headers/ACKs/retries), max datagram <= 1232 B, host encode p99 <= 1.0 ms, client apply p99 <= 0.5 ms at 5,000 parties, Gate B host digest + per-seat projection digest & battle-switch transitions intact with zero private-data leakage'
  - 'Big Map 3D Client & UI (1,000 settlements, 5,000 parties, 1920x1080): deb19.lan CPU frame p99 <= 8.0 ms (max <= 12.0 ms), gpc21 GPU p99 <= 4.0 ms, startup-to-first-usable-world <= 1500 ms, frame_arena peak <= 16 MiB, Reference/Ledger/Residents/plaques smooth with zero client/ui/ edits'
  - 'Independent astra (reviewer role) APPROVE on plan and every implementation stage, full mise run check + campaign_client tests + Gate A/B/C + live-battle smoke (debug & release) green with zero forbidden M2 file edits across full stage commit range'
---

# task/campaign-perf-scale

## Purpose
Eliminate tiny-map 1x campaign stutter and achieve orders-of-magnitude simulation, replication, 3D rendering, and UI performance scaling cleanly to a 200x200 km map with 1,000+ settlements and 5,000 mobile parties, verified via quiet before/after benchmarks on `agent1@deb19.lan` (and `gpc21` GPU).

## Scope
In:
- Stage P0: Honest benchmark & profiler harness (`bench/campaign_world/main.pmr` `stress-big` + `bench-net` + `export-big-pack`; `core/campaign_net/transport.pmr` raw UDP wire byte/datagram counters; `campaign_client/{main,world_render}.pmr` `--bench` with 7-pass GL `TIME_ELAPSED` GPU profiling, `wall_frame_ms`/`gpu_query_wait_ms`/`swap_ms`, real `follow_party` camera & hover path, `selected_lights_max`, startup-to-first-usable-world) + quiet `agent1@deb19.lan` (`load1 <= 0.30`, zero competing GPU jobs) & `gpc21` baseline capture.
- Stage P1: Simulation orders-of-magnitude overhaul (`core/campaign_world/`, `core/campaign_save/`): lift hard scale caps (`MAX_NAV_CELLS`, density-derived `MAX_TRACKS = 16384`, `MAX_ROUTE_HOPS = 256`, `MAX_WAYPOINTS = 64`, loader caps + hash-indexed ID resolution in `load.pmr`, unbounded hostile identity set replacing 64-bit bitmask), bump `SAVE_VERSION = 4` together with authoritative layout changes + fix `O(H^2)` save decode dedup, O(`good_count`) bit-exact integer `party_custody_good_qty` cargo weight + O(1) open-addressed `lot_hash` preserving canonical `world.holdings` order, `PartySpatialGrid` + `TrackSpatialGrid`, `dist^2` sight early-out, fast A* (`Partial`/`Arrived`/`Blocked`) + exact monotone DDA cell-walk, precomputed road arc-lengths, exact supplier edge-sequence capture (keeping exact 06:00 semantics, zero time-slicing), O(1) rights index, active-only schedules/obligations/witnesses/accounts, AABB-culled `build_nav_grid`, zero steady-state arena leaks, `prev_heading_rad`.
- Stage P2: Wire replication, persistent client mirror & butter-smooth motion (`core/campaign_net/`, `campaign_server/`, `campaign_client/{battle_mode,map_view,main}.pmr`, `mise-tasks/`): separate disk save from live wire replication (`NET_VERSION = 4`, `HOST_SNAP_VERSION = 4`), per-seat filtered baseline (`S2C_BaselineChunk` + `baseline_epoch`, zero private-data leak) into persistent client mirror `World` (zero per-tick `World.create()`/`NavGrid` rebuilds), reliable revision-tracked state deltas (`S2C_StateDelta`, ACKed only after successful mirror application, explicit AoI/dock/death tombstones) separated from replaceable 20 Hz quantized motion samples (`S2C_MotionFrame`, `<= 1200 B` safe MTU, near/far tiers, burst cap), reliable generation-bound `S2C_BattleTransition` removing `host.pmr:846` full-world preflight wall, monotonic step-size-independent 20 Hz host motion sampling with explicit `motion_epoch` discontinuity handling + client playout buffer & smooth damped `follow_party` camera, `pace::Pacer` on standalone server, Gate B authoritative digest + per-seat projection digest tests, distinct release/debug binary outputs (`build:campaign-release` / `run:campaign`).
- Stage P3: 3D terrain, static VBO chunking, frustum/shadow culling, M2-safe per-actor `pose::Detail.Tiered` LOD & profiled Intel HD 630 shader/renderer optimization (`campaign_client/world_{geom,scene,render,shaders}.pmr`): conservative spatially accelerated `WorldTerrain.build` & O(1) bridge lookup & verified adaptive raycast + dynamic near/far precision, kill `pad_party_slots` via per-actor `pose::pose(Detail.Tiered, frame=some(sight))` consuming exact `Posed` counts + deterministic `actor.view.agent` appearance re-stamping (zero `client/pose.pmr` edits), static landscape + static settlement blocks in frustum-culled spatial GPU `STATIC_DRAW` chunks, conservative shadow-frustum culling (including casters outside camera frustum), per-pass profiled GPU cuts (skip unused G-buffer MRT/resolve when `outline_strength <= 0`, midday point-light gate & spatial emitter cull, verified shader cuts keeping `gritty_lowfi` look intact), shader warm-up, 100 ms debounced resize, `gl::flush()`, minimized-window sleep.
- Stage P4: Map overlay decluttering, spatial hit-testing & virtualized modals (`campaign_client/{map_view,panels,main}.pmr`): single visibility pass/frame, O(1) visible-set / spatial hover & click hit-tests (including tracks & crossings, preserving nearest-hit & unlabelled selection), zoom-adaptive decluttered plaque budget, paginated/virtualized Reference & Ledger & Residents/Offers before formatting/nested scans (zero `client/ui/` edits), verified via `--bench-panel` and dense-cluster/page/stale-click tests.

Out:
- Modifying forbidden M2 files (`content/battle/*.json`, `core/battle/{contact,melee,sim,ai}.pmr`, `client/{pose,idle,banners}.pmr`, `client/ui/{layout,draw}.pmr`).
- Road caravan interaction gameplay feature (tracked separately in parent `U-GROKONLCXAIQMLC6` Harvest; do not mix gameplay scope into performance overhaul).
- Modifying `/home/agent1/devel/horse-and-sword` (`main`).

## Context & constraints
- Worktree: `gpc21:/scratch/agent1/horse-and-sword/campaign-spike` (`campaign-spike` branch); builds strictly under `$HAS_BUILD=/scratch/agent1/horse-and-sword/build`.
- Primary benchmark host: `agent1@deb19.lan` (Intel Core i5-7500 @ 3.40 GHz, 4C/4T, `performance` governor, Intel HD Graphics 630, Debian 13 / glibc 2.41 matching `gpc21`), run under `flock /run/lock/campaign-bench-agent1.lock` when quiet (`load1 <= 0.30`, zero competing GPU jobs). Secondary GPU card host: `gpc21` (RTX 3080 Ti) for dedicated GPU frame time checks.
- Pomar thread rule (`L-YIIHWFQG5A7WSGL2`): spawned threads cannot call `#alloc` (cannot spawn `serve::serve` or allocate OS arenas); loopback host stays cleanly structured without violating `#alloc` rules while keeping tick+delta cost sub-millisecond.
- Authoritative host invariant (`D-Y2CTB5SOQUWWXMAL`, `PILLARS.md`): single-player loopback uses the exact same host-authoritative UDP protocol as co-op; content holds values, code holds mechanisms; save/net format versions bump cleanly and fail loudly on mismatch.
- `stage6-battle-loop.ask.json` remains open on the dert shelf awaiting owner answers.

## Next
Finish Stage P0 harness fixes (addressing `astra` r1 Blocking #1–#4), capture quiet `agent1@deb19.lan` (`load1 <= 0.30`, zero competing GPU jobs) + `gpc21` baseline numbers with 7-pass GPU breakdown, re-submit to `astra` for plan + P0 `APPROVE`, then start Stage P1.

## Evidence
- **Stage P0 exploratory run (pre-fix, contended on `deb19.lan`, `2026-12-29`):**
  - Archived as exploratory logs: `campaign-spike/evidence/perf-p0-exploratory-contended-{deb19,gpc21}.log`.
  - Independent `astra` r1 review archived at `campaign-spike/reviews/p0-plan-review-r1.md` (`REQUEST_CHANGES`, 8 blocking issues — all being addressed in P0 harness fixes and revised `DESIGN.md`/`PLAN.md`/`STATE.md`).
- *(Authoritative quiet Stage P0 baseline logs to be recorded here once the fixed harness completes on quiet `deb19.lan` and `gpc21`.)*

## Harvest
<!-- Harvest candidates for decisions/learnings/backlog. -->
