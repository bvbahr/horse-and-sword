---
date: 2026-12-30
read_if:
  - you edit client/glide.pmr shift offsets, trunk_yaw transitions, or culling reach bounds
refs:
  - client/glide.pmr#step
  - client/glide.pmr#begun
  - client/glide.pmr#rotate_y
  - client/glide.pmr#clamp_shift
---

# L-IOH6YNNXQ5FSF6SQ Lean-limb glide residuals require frame-aligned shift rotation and unconditional 2M clamping

## Observation
When a leaning limb continues an active glide across changing `trunk_yaw` frames or rig switches, an unrotated or unbounded residual `off.turn.shift` drifts out of the rider's rotating frame and can exceed the static `shift_most = 3 * pose_shift_most` culling budget assumed by `reach_of`.

## Why it matters
Rotating ongoing `off.turn.shift` residuals by `safe_yaw - was_yaw` only on continuation frames (`begun == none`), unconditionally clamping residual shifts to `2 * pose_shift_most`, and clearing trailing limb slots guarantees `||drawn.shift|| <= 3 * pose_shift_most` so `reach_of` never falsely culls a leaning or rig-switching soldier (`D-T35VGH4NM46SFMPL`). This stops applying only if culling stops bounding glide shifts at `3 * pose_shift_most`.
