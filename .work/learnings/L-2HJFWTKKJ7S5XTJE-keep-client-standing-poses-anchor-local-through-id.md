---
date: 2026-12-30
read_if:
  - editing client/pose.pmr standing transforms, idle frames, saddle carry, or post-idle IK
refs:
  - client/pose.pmr#pose_standing
  - client/pose.pmr#place_moved
---

# L-2HJFWTKKJ7S5XTJE Keep client standing poses anchor-local through idle, blending, and IK

## Observation
Recovering a pinned limb's local parent frame from world-translated `f32` `Moved` transforms during partial or full idle subtracts `±100,000 m` coordinates (`7.8125 mm` ULP), wiping out millimeter-scale torso sway and producing `~0.9–1.7 deg` IK rotation drift at wide-field coordinates.

## Why it matters
Keeping `pose_standing` transforms (`rest_origin`, `origin`, `upright`, `carried`, `saddle.frame`, `limbs.moved`, `limbs.idle`, and `mixed` blends) relative to a single per-agent `anchor = Vec3(agent.x, ground_y, agent.z)` and adding `anchor` once inside `place` and `place_moved` preserves `0.0 deg` 100 km rotation parity across active, full-idle, partial-idle, rearing, and unmounted poses with zero extra heap allocation while still feeding world `(agent.x, agent.z)` to spatial idle noise.
