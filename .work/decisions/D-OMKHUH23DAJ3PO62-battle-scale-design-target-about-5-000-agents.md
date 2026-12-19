---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are sizing a battle, choosing LOD or aggregation, or setting a performance budget
refs:
---

# D-OMKHUH23DAJ3PO62 Battle scale design target: about 5,000 agents

## Context
Owner's kickoff answer `battle-scale`, 2026-12-19: about 5,000 agents on the field at once. The reference-machine target is lower (1,000 actors, see the reference machine decision), and how the two relate is open.

## Decision
Battles are designed for about 5,000 agents each.

## Why
2,000 was safer and 20,000+ needs aggregate simulation and GPU-driven rendering at much higher risk; 5,000 is clearly beyond the genre baseline while staying reachable with LOD.

## Consequences
LOD tiers and formations as the unit of navigation are expected; the spikes must settle how this design target relates to the 1,000-actor budget on the reference machine.
