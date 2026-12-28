---
date: 2026-12-28
read_if:
  - you optimize battle sim enemy searches, grid walks, or interpret crush vs formation bench results
refs:
  - core/battle/sim.pmr#best_enemy_in
  - core/battle/sim.pmr#unshoved
  - core/battle/world.pmr#Placed
---

# L-H2NRI7U3SHWQN7FI Benchmark enemy-search sim changes on disciplined formation battles rather than brawl crush

## Observation
In `battle-crush`, all 5,000 `brawl` agents lock onto targets in the opening ticks and hold them until death, so enemy-search walks barely run after ticks 0–7 and whole-tick deltas mainly reflect binary-layout shifts visible in untouched `march` and `resolve` phases. Disciplined formation scenarios (`coop`, `bench`, `four_tiers`), where rear and front ranks continuously re-evaluate foes, cleanly expose `steer` savings.

## Why it matters
Using `battle-crush` alone to judge enemy-search optimizations risks misreading layout noise as flat performance or regression. Evaluate enemy-search changes with interleaved unpaced runs across formation scenarios alongside the official sim gate, inspecting untouched phases as a layout-drift control. This holds while `battle-crush` remains an all-`brawl` scenario.
