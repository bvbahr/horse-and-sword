---
date: 2026-12-20
read_if:
  - you rely on the state hash to catch a sim change
  - you add state that outlives an agent's death
refs:
  - core/battle/world.pmr#digest
---

# L-OPS23E2ZTBODPR3Z The world digest skips fallen agents, so it cannot see a fault in their state

## Observation
`world::digest` hashes only living agents, so corpses flipping between two positions every tick (fixed in t-still-corpses, U-A4ANPFT6IMGBXGRK) left the 1- and 4-thread hashes equal and unchanged; the fix did not move them either.

## Why it matters
A passing hash check says nothing about what the dead carry, yet players see corpses; a fault there needs its own look (a run, a screenshot), not the hash.
