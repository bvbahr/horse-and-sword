---
date: 2026-12-20
read_if:
  - you change posing, rigs or limb turns
refs:
  - client/pose.pmr
  - client/poses.pmr
---

# L-5REH3S6WUC66HPSC Performance: turning limbs adds no posing cost when held poses keep their matrices from load

## Observation
On gpc21 in paired runs (release client, offscreen), crush full (66.5k blocks) took CPU pose p50 1.61 ms before limbs and 1.21 ms after; melee and the tiered runs were the same or lower.

## Why it matters
Held guards and rest reuse a rotation worked out at load, so the sines run only while a limb blends, and far tiers carry no rig. More limbs or poses stay cheap as long as that holds; a pose blended every frame for every agent would not.
