---
date: 2026-12-20
read_if:
  - you add per-agent state to the battle sim, or weigh melee's cost
refs:
  - core/battle/world.pmr
---

# L-E7Y7MYDA5E6ECSCN Performance (our design): what per-agent melee state costs the sim

## Observation
Against main before melee, the sim tick costs 24 % more at p50 on the co-op bench and 39-42 % more on the crush; the World holds 56 B an agent for it, the host's rewind history 2.34 MB and the snapshot history about 968 KB for 5,040 agents.

## Why it matters
The co-op tick is still about a fifth of the 8 ms bar back to back, but the crush, where all fight, carries most of the cost; it is the case to watch.
