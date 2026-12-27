---
date: 2026-12-27
read_if:
  - the battle sim's tick is over budget, or you change how steer walks the grid
refs:
  - core/battle/sim.pmr#from_overlaps
  - core/battle/world.pmr#Placed
---

# L-USP4MQFMAN6QYDCX Performance (our design): the sim's grid walks wait on memory and on how many they visit

## Observation
On the crush on deb19, half the tick was steer pushing each agent off the bodies it overlaps. A branch-free form of that walk cost 1 ms more, so its branches predicted well. Reading each neighbour's place, width and side from a copy kept beside the grid's items, instead of from arrays indexed by agent, saved 0.5 ms. Walking only the cells a touching body could be in saved 1 ms more. The digests stayed the same.

## Why it matters
The grid's walks are bound by memory and by how many agents they visit, not by arithmetic. Look there first when the sim's tick is over budget.
