---
date: 2026-12-20
read_if:
  - you are optimizing procedural posing, idle motion, 3D Simplex fields, or LOD tier budgets for thousands of agents
refs:
  - client/idle.pmr
  - client/pose.pmr
---

# L-L2VHVQYJHXXB5LYR Fast-exit idle slots and skip lower-body stance math on Tier-1 LODs to keep 5,000-agent posing above 300 fps

## Observation
On 5,000-agent render_bench (tiered, max_tier=1 <= 200 m, up to 3,824 mid-tier soldiers), calling 3D Simplex noise unconditionally inside each cooldown slot, stance epoch, and post-halt tracker pushed cpu pose p99 from 0.71 ms (off) to 4.93 ms (159 fps p99). Checking the 22% refractory gap, beat timing window, and probability bounds before calling simplex3, skipping lower-body stance/leg/torso/arm math on Tier-1 LODs (which only tag head/shield/weapon/pole so combined legs+body stay grounded), and skipping simplex wave work in step_track for inactive far tiers cut cpu pose p99 nearly in half to 2.77 ms (318 fps p99) with bit-identical visual output.

## Why it matters
Per-agent procedural motion scales cleanly to 5,000+ agents only when cheap deterministic bounds reject quiet frames before evaluating noise or trig, and when mid/far LOD tiers compute exclusively the limb channels their tier geometry actually carries.
