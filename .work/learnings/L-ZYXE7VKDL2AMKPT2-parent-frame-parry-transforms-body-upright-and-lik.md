---
date: 2026-12-28
read_if:
  - changing client/pose.pmr met_by_weapon, client/parry.pmr off_upright, or client/poses.pmr like/without/parry inheritance
refs:
  - client/pose.pmr#met_by_weapon
  - client/parry.pmr#off_upright
  - core/shapes/poses.pmr#carries_branch
  - core/shapes/poses.pmr#arm_of
---

# L-ZYXE7VKDL2AMKPT2 Parent-frame parry transforms body upright and like-without tracks dropped guard limbs

## Observation
When a parry limb hangs under a tilted parent limb, transforming only the body origin into the parent frame leaves body-clearance projection aligned to the parent frame's XZ plane rather than the body's upright axis; at a 20-degree parent tilt and 1.4 m height that drift exceeds the 0.2 m parry clearance bound. Separately, inheriting guards across `like` and `without` cannot treat a remapped `-1` guard limb as harmless, because a base rig whose default `guards_with` survives may still lose a per-aim override limb unless dropped limbs are tracked distinctly from non-guarding rigs.

## Why it matters
Any turning-body rig or shared shape-schema reader that evaluates non-root parries or `like`/`without` inheritance must carry the transformed body upright axis alongside `middle` and reject dropped inherited guard or parry limbs unless replaced, while keeping branching-trunk parry yaw forbidden so the chest never turns to reach a blow.
