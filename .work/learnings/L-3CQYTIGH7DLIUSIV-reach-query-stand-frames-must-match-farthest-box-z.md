---
date: 2026-12-30
read_if:
  - modifying core/battle/reach.pmr blow reach checks or core/battle/forms.pmr bake_bytes_needed capacity guards
refs:
  - core/battle/reach.pmr#blow_meets_target_ticks
  - core/battle/reach.pmr#drawn_reach_m_ticks
  - core/battle/forms.pmr#bake_bytes_needed
---

# L-3CQYTIGH7DLIUSIV Reach query Stand frames must match farthest_box_z_bound rounding order and bake_bytes_needed must include Form array bytes

## Observation
Placing dist_m in Stand.y rather than contact::meets(..., 0.0, dist_m, 0.0) changes f32 cancellation relative to farthest_box_z_bound, and omitting total_forms * sizeof(Form) from bake_bytes_needed undercounts Arena capacity on large mod packs.

## Why it matters
Shared zero-distance Stand.aligned frames prevent false reach hits above the analytical bound, and counting Form storage at both bake checks keeps capacity rejection fail-closed before allocation.
