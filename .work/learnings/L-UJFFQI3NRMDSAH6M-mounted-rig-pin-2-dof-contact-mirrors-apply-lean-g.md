---
date: 2026-12-30
read_if:
  - Modifying mounted Rig.pin contact solids, pin_rotates_yaw gating, pin broad-phase bounds, or 2-DOF contact tie-breaking
refs:
  - core/battle/forms.pmr#pin_pose_at
  - core/battle/forms.pmr#pin_bounds
  - core/battle/contact.pmr#follow
---

# L-UJFFQI3NRMDSAH6M Mounted Rig.pin 2-DOF contact mirrors apply_lean gating and sqrt(2) reach bounds

## Observation
Resolving mounted `Rig.pin` contact solids dynamically at a struck rider's live 2-DOF relative yaw revealed three parity and soundness constraints: yaw-rotating the pin parent only matches client posing when the rig declares a `leans` range carrying that parent limb (a rig with `leans == none` leaves authored turns unrotated, so forcing yaw rotation introduces hundreds of millimetres of drift at full lean); the XZ bounding metric `reach_of` can exceed an OBB's Euclidean half-extent radius by up to `sqrt(2)` under 3D rotation, so yaw-invariant broad-phase radii feeding `core_m` must budget for `sqrt(2)` rather than the ball radius alone; and evaluating mounted pins after `moveds` with contiguous tie-break indices keeps equal-time, equal-distance hit selection bit-identical to brute-force order.

## Why it matters
Any future change to mounted `Rig.pin` pose evaluation, broad-phase bounding, or hit-order tie-breaking must keep `pin_rotates_yaw` strictly aligned with client `apply_lean` eligibility, preserve the `sqrt(2)` reach margin whenever bounding 3D-rotated OBBs in XZ, and retain `stills` → `moveds` → `pins` index ordering. The `leans`-only yaw gate stops holding only if client posing ever rotates a mounted rig's `trunk_yaw` without a declared `leans` range.
