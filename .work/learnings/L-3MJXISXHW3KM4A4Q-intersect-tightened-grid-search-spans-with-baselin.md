---
date: 2026-12-28
read_if:
  - you tighten spatial grid cell spans, change Beside bounds, or optimize grid range searches
refs:
  - core/battle/sim.pmr#Beside
  - core/battle/sim.pmr#nearest_enemy_in
  - core/battle/sim.pmr#best_enemy_in
---

# L-3MJXISXHW3KM4A4Q Intersect tightened grid search spans with baseline cell bounds to prevent boundary over-admission

## Observation
A range-tightened cell span computed from coordinate bounds (`at ± (range + slack)`) can admit an extra outer column that a cell-centered `cell ± ceil(range / size)` scan never visits (for example, when `at` lies one `f32` ULP below a cell edge and subtraction across the boundary rounds the distance down to `range`), changing targeting and digests; full-field reference tests also miss this over-admission unless constrained to the same baseline cell span.

## Why it matters
Any digest-preserving grid span tightening must intersect its coordinate-based interval with the baseline cell-centered interval (while keeping coordinate-proportional rounding slack up to 100 km), and parity tests must filter reference scans to the same baseline cell span. This holds as long as grid-walk optimizations are required to preserve exact simulation digests.
