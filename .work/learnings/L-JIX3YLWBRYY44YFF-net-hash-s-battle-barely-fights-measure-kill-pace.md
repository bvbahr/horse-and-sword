---
date: 2026-12-21
read_if:
  - you judge how a rules change moves kill pace or battle length
refs:
  - mise-tasks/net/hash
  - bench/battle/main.pmr
---

# L-JIX3YLWBRYY44YFF net:hash's battle barely fights; measure kill pace on the co-op battle

## Observation
The net:hash battle loses about 16 of 5040 by tick 1200: the strafe arcs moved its alive count 5030 to 5024, while the co-op battle over 3600 ticks went from 2441 to 1925 alive.

## Why it matters
net:hash proves determinism, not pace. Judge kill pace with bench-battle --scenario coop --ticks 3600 (and the hosted co-op run), before and after.
