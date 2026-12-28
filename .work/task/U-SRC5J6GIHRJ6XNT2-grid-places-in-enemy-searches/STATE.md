---
phase: finalize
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
Finalize and close `U-SRC5J6GIHRJ6XNT2`.

## Evidence
- **Commits:** `49a3c9c` (`world::Placed.mounted` packed in existing 16-byte stride `#sizeof(world::Placed) == 16`, `unshoved`/`nearest_enemy_in`/`best_enemy_in` reading `w.cell_placed`, live `nearest_enemy_live_in` path for `face_at_foe`, `Beside.in_range` with wide-field slack, 3 determinism/wide-field/live-freshness unit tests), `4a968f5` (Fix Round 1: intersect `Beside.in_range` with baseline `cell ± ceil(range / size)` bounds + regression test for `astra`'s exact `x = 1.9999998807907104` / `enemy = 10.0` counterexample and mirrors), merged `--no-ff` cleanly into `main`.
- **Determinism:** 59/59 shipped scenarios (28 scenarios × 1t/4t + `hosting:coop` + `coop_3600` 1t/4t), `net:hash` (`0x9794cfeb499a165c` 1t/4t), and `deb19` gate digests (`battle-crush` `0xaea37ea91e5edb38`, `battle-coop-paced` `0x81eb62351e83fe4f`) produced 0 bit diffs against baseline `34f0ab9`.
- **Benchmarks (`deb19`, governor `performance`):**
  - Final commit `4a968f5` interleaved unpaced formation runs (3 repeats, 1t, quiet `load1 0.29`): `coop` (3600t, 5040 agents) tick `1.859/2.244 → 1.833/2.221 ms` (`-26/-23 µs`), steer `1.419/1.670 → 1.396/1.649 ms` (`-23/-21 µs`), `grid` `0.000/0.000`; `bench` (3600t, 5000 agents) tick `2.250/2.565 → 2.199/2.529 ms` (`-51/-36 µs`), steer `1.819/2.106 → 1.769/2.071 ms` (`-50/-35 µs`), `grid` `0.000/-0.001`.
  - Official `bench:gate` (5 repeats, `34f0ab9` vs `49a3c9c`): `battle-crush-1t` (`2.708/3.499 → 2.727/3.505 ms`), `battle-crush-4t` (`1.148/1.378 → 1.173/1.432 ms`, all-`brawl` flat within layout noise), `battle-coop-paced-1t` quiet repeats (`2.475/2.754 → 2.455/2.713, 2.474/2.715 ms`, `-20..-1 / -41..-39 µs`); all comfortably inside the `8.0 ms` p99 gate bar.
- **Independent review (`astra`):** Round 1 (`horse-and-sword.grid-places-review`) found 1 Medium (`Beside.in_range` boundary over-admission past baseline cell span, 0 High, 0 Low); Fix Round 1 (`4a968f5`) resolved it; Verification Pass 1 returned **APPROVE** (0 High · 0 Medium · 0 Low).
- **Full verification gates on merged `main`:** `mise run check` PASS, `mise run check:traps` PASS, `mise run net:hash` PASS (`0x9794cfeb499a165c` 1t/4t), `mise run save:resume` PASS (`300/300` × 4, byte-identical final saves `5075536 B`, `5075536 B`, `1127946 B`, `3288500 B`), `mise run smoke` PASS on `49a3c9c` (`229.28s`).

## Harvest
- [x] learning: `L-3MJXISXHW3KM4A4Q` — Intersect tightened grid search spans with baseline cell bounds to prevent boundary over-admission
- [x] learning: `L-H2NRI7U3SHWQN7FI` — Benchmark enemy-search sim changes on disciplined formation battles rather than brawl crush
