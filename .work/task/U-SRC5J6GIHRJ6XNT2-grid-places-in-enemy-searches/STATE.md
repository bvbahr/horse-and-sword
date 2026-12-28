---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - the walks inside steer read the grid's copy, and the digests are unchanged
  - the gate shows what it saved
---

# task/grid-places-in-enemy-searches

## Purpose
Have the steer-time enemy-search and comrade-push grid walks (`best_enemy_in`, steer-time `nearest_enemy_in`, and `unshoved` in `core/battle/sim.pmr`) read each neighbour's position, radius, side (and mounted flag if helpful without growing `world::Placed` beyond 16 bytes) from the cache-local `w.cell_placed` array instead of random-indexing per-agent world arrays, while keeping `face_at_foe` safe between ticks and preserving bit-identical simulation digests.

## Scope
In: `core/battle/sim.pmr` (`unshoved`, `nearest_enemy_in`, `best_enemy_in`, `face_at_foe`, `build_grid`), `core/battle/world.pmr` (`struct Placed` only if adding `mounted: bool` keeps layout tight and improves `best_enemy_in`), targeted determinism/correctness tests (including between-tick `face_at_foe` freshness and wide-field `Beside` parity if cell bounds are tightened), and before/after sim-gate measurements.
Out: changing simulation behavior or target scoring rules, altering `net:hash` or any scenario digest, modifying `check_horse` (active on concurrent branch `spear-stop-latency-and-rears`), or changing save/wire formats.

## Context & constraints
- `L-USP4MQFMAN6QYDCX`: grid walks are bound by memory latency and agents visited; reading `w.cell_placed[slot]` beside `w.cell_items[slot]` saved ~0.5 ms in `Push.from_overlaps`.
- `L-MFJOWMT6VETCYCFU`: any cell-skipping geometry (`Beside.of`) must scale slack with coordinate magnitude up to 100 km (`1e-6 * coord`).
- `L-LY3C7TPTHFZR75XU`: build layout alone moves `steer` by up to 0.35 ms; measure whole-tick and phase timings cleanly with `bench:gate` / `mise-tasks/bench/gate` against `main` (`b3cb34b`).
- `D-K3DMTQMUGWL5MFSR`: battle sim is f32 SoA, double-buffered, with only `steer` in parallel.
- Critical correctness constraint: `face_at_foe` is called between ticks (e.g. for scripted players) when `w.cell_placed` can be stale relative to `w.x`/`w.y`; it must keep reading live `w.x`/`w.y`/`w.side` (a path of its own) rather than stale `cell_placed`!
- Avoid touching `check_horse` in `core/battle/sim.pmr` (lines ~1976-2016) so this task stays conflict-free with `task/spear-stop-latency-and-rears`.

### Origin
Promoted from backlog: B-AFPYEVW62YNSIXMF Read the grid's copy of places in the enemy searches too

### Why
- best_enemy_in and unshoved walk the grid the way the overlap push did, reading places, sides and kinds by agent index. After task/grid-holds-places they are the next largest walks in steer.
- nearest_enemy_in is also called between ticks by face_at_foe, for scripted players, when the grid's copy of the places is stale. It would need a path of its own.

### Done-when
- the walks inside steer read the grid's copy, and the digests are unchanged
- the gate shows what it saved

### Notes
From task/grid-holds-places (U-U7WIANQZXTZVJ2PO).


## Next
Launch Slot 1 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/grid-places-enemy-searches` to switch steer-time grid walks (`best_enemy_in`, `nearest_enemy_in`, `unshoved`) to `w.cell_placed`, keep `face_at_foe` live, verify bit-identical digests across all scenarios, and measure sim-gate savings.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
