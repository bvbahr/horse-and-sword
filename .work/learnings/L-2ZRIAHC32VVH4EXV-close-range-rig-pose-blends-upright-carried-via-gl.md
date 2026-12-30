---
date: 2026-12-30
read_if:
  - writing Rig.pose tests that isolate trunk_yaw glide lag from close-range idle blending
refs:
  - client/pose.pmr#pose_standing
---

# L-2ZRIAHC32VVH4EXV Close-range Rig.pose blends upright carried via glide.idles() on zero to non-zero trunk_yaw even with Idle.off

## Observation
Within rest_within_m, transitioning out of trunk_yaw == 0.0 ramps glide.idles() even when Idle.off is active.

## Why it matters
Isolating pure yaw-glide lag in Rig.pose tests requires either Detail.Full beyond rest_within_m (close == false) or starting from a settled non-zero yaw.
