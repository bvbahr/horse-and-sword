---
phase: execute
parent: U-GROKONLCXAIQMLC6
owner:
  - BR
  - agy
created: 2026-12-29
success_criteria:
  - 'Tiny Vale (1x and 6x FF, 1920x1080): 0 frozen motion frames, visual step jitter ratio <= 1.5x, deb19.lan CPU frame p99 <= 4.0 ms (max <= 8.0 ms), gpc21 GPU p99 <= 2.0 ms'
  - 'Big Map Simulation (200x200 km, 1,000 settlements, ~2,500 curved roads, rivers/flood, 5,000 parties incl. active raiders/wardens/fleeing/player, deb19.lan quiet --release): 24h-crossing frame p99 <= 0.5 ms (1x), <= 1.0 ms (4x), <= 2.0 ms (12x) with max <= 4.0 ms, day p99 <= 25.0 ms, 0 B/day arena leak, build_nav_grid <= 500 ms'
  - 'Replication & Smoothness (20 Hz delta + AoI into persistent client mirror, no per-tick World.create/NavGrid rebuild): <= 1.5 Mbit/s mean / <= 3.0 Mbit/s peak per seat, max datagram <= 1232 B, host encode p99 <= 1.0 ms, client apply p99 <= 0.5 ms at 5,000 parties, Gate B invariants & battle-switch transitions intact'
  - 'Big Map 3D Client & UI (1,000 settlements, 5,000 parties, 1920x1080): deb19.lan CPU frame p99 <= 8.0 ms (max <= 12.0 ms), gpc21 GPU p99 <= 4.0 ms, startup <= 1500 ms, frame_arena peak <= 16 MiB, Reference/Ledger/plaques smooth with zero client/ui/ edits'
  - Independent astra (reviewer role) APPROVE on plan and every implementation stage, full mise run check + campaign_client tests + Gate A/B/C + live-battle smoke green with zero forbidden M2 file edits
---

# task/campaign-perf-scale

## Purpose
Eliminate tiny-map 1x campaign stutter and achieve orders-of-magnitude simulation, replication, 3D rendering, and UI performance scaling cleanly to a 200x200 km map with 1,000+ settlements and 5,000 mobile parties, verified via quiet before/after benchmarks on `agent1@deb19.lan` (and `gpc21` GPU).

## Scope
In:
- Stage P0: Honest benchmark & profiler harness (`bench/campaign_world/main.pmr` `stress-big` + `bench-net`; `campaign_client/{main,world_render}.pmr` `--bench` with GL timer queries & smoothness telemetry) + quiet `agent1@deb19.lan` / `gpc21` baseline capture.
- Stage P1: Simulation orders-of-magnitude overhaul (`core/campaign_world/`): lift hard scale caps (`MAX_NAV_CELLS`, `MAX_TRACKS`, `route` hops, loader caps, 64-hostile bitmask), O(1) incremental cargo & indexed lot lookups, `PartySpatialGrid` + `TrackSpatialGrid`, `dist^2` sight early-out, A* & DDA string-pulling overhaul, precomputed road arc-lengths, reuse `find_cheapest_supplier` routes, O(1) rights index, active-only event schedules/deadlines, per-person account index, AABB-culled `build_nav_grid`, zero steady-state arena leaks, `prev_heading_rad`.
- Stage P2: Wire replication, persistent client mirror & butter-smooth motion (`core/campaign_net/`, `core/campaign_save/`, `campaign_server/`, `campaign_client/{battle_mode,map_view,main}.pmr`): fix O(H^2) save decode dedup, separate disk save from live wire replication (`NET_VERSION = 4`), one-time join baseline into persistent client mirror `World` (zero per-tick `World.create()`/`NavGrid` rebuilds), 20 Hz quantized delta + spatial-AoI snapshots (`<= 1200 B` self-contained UDP packets, near/far tiers, burst cap), continuous host subtick position sampling + client multi-sample playout interpolation (0 frozen frames at 1x/4x/6x/12x), smooth damped `follow_party` camera, `pace::Pacer` on standalone server, `--release` play task (`build:campaign-release` / `run:campaign`).
- Stage P3: 3D terrain, static VBO chunking, frustum/shadow culling, `pose::Detail.Tiered` LOD & shader/renderer optimization (`campaign_client/world_{geom,scene,render,shaders}.pmr`): spatially accelerated `WorldTerrain.build` & O(1) bridge lookup & adaptive raycast + dynamic near plane, kill `pad_party_slots` dummy actors, static landscape + static settlement blocks in frustum-culled spatial GPU `STATIC_DRAW` chunks, frustum-culled + distance-tiered dynamic parties, shadow-frustum culling, skip unused G-buffer MRT/resolve when `outline_strength <= 0`, midday point-light gate & spatial emitter cull, shader warm-up, 100 ms debounced resize, `gl::flush()`, minimized-window sleep.
- Stage P4: Map overlay decluttering, spatial hit-testing & virtualized modals (`campaign_client/{map_view,panels,main}.pmr`): single visibility pass/frame, O(1) visible-set / spatial hover & click hit-tests, zoom-adaptive decluttered plaque budget, paginated/virtualized Reference & Ledger tables & O(1) resident lookup with zero edits to `client/ui/`.

Out:
- Modifying forbidden M2 files (`content/battle/*.json`, `core/battle/{contact,melee,sim,ai}.pmr`, `client/{pose,idle,banners}.pmr`, `client/ui/{layout,draw}.pmr`).
- Road caravan interaction gameplay feature (tracked separately in parent `U-GROKONLCXAIQMLC6` Harvest; do not mix gameplay scope into performance overhaul).
- Modifying `/home/agent1/devel/horse-and-sword` (`main`).

## Context & constraints
- Worktree: `gpc21:/scratch/agent1/horse-and-sword/campaign-spike` (`campaign-spike` branch); builds strictly under `$HAS_BUILD=/scratch/agent1/horse-and-sword/build`.
- Primary benchmark host: `agent1@deb19.lan` (Intel Core i5-7500 @ 3.40 GHz, 4C/4T, `performance` governor, Intel HD Graphics 630, Debian 13 / glibc 2.41 matching `gpc21`), run under `flock /run/lock/campaign-bench-agent1.lock` when quiet (`load1 <= 0.3`). Secondary GPU card host: `gpc21` (RTX 3080 Ti) for dedicated GPU frame time checks.
- Pomar thread rule (`L-YIIHWFQG5A7WSGL2`): spawned threads cannot call `#alloc` (cannot spawn `serve::serve` or allocate OS arenas); loopback host stays cleanly structured without violating `#alloc` rules while keeping tick+delta cost sub-millisecond.
- Authoritative host invariant (`D-Y2CTB5SOQUWWXMAL`, `PILLARS.md`): single-player loopback uses the exact same host-authoritative UDP protocol as co-op; content holds values, code holds mechanisms; save/net format versions bump cleanly and fail loudly on mismatch.
- `stage6-battle-loop.ask.json` remains open on the dert shelf awaiting owner answers.

## Next
Finish Stage P0 profiler harness, capture quiet `agent1@deb19.lan` + `gpc21` baseline numbers, update `DESIGN.md`/`PLAN.md`, and run independent `astra` plan review before starting Stage P1.

## Evidence
- **Stage P0 baseline captured (`2026-12-29`):**
  - `gpc21` log: `campaign-spike/evidence/perf-p0-baseline-gpc21.log` — Vale 1x Release `frame_cpu p50=0.440 / p99=1.499 ms`, `gpu p50=1.556 / p99=1.624 ms`, `motion: 124/299 frozen (41.5%), jitter=6.000x`; Vale 6x Release `212/299 frozen (70.9%), step_max=191.71 m`; Vale 1x Debug `startup=2944 ms, frame_cpu p99=2.205 ms`.
  - `deb19.lan` log: `campaign-spike/evidence/perf-p0-baseline-deb19.log` (note: `loadavg 4.58..7.23` from concurrent `agent2` `./search` + `./actor_demo`): `stress-big 1000x5000` `full_day p50=7482.8 / p99=8725.8 ms`, `morning_planner p99=181.2 ms`, `frame_1x max=199.94 ms`, `frame_4x p99=7.53 ms`, `frame_12x p99=15.43 ms`, `arena_growth=23183 B/day`, `active_tracks=256 (capped)`; `bench-net` Vale 1x `1045 Kbps, 122/299 frozen, jitter=6.000x`, Big 1000x5000 `3,513,617 B > 1 MiB (0 snaps received!), host_step p99=68.62 ms`; `campaign --bench` Vale 1x Release `frame_cpu p99=3.079 ms`, `Intel HD 630 gpu p50=92.25 / p99=114.19 ms`, `46/119 frozen, jitter=6.000x`.

## Harvest
<!-- Harvest candidates for decisions/learnings/backlog. -->
