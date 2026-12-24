---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are sizing a battle, choosing LOD or aggregation, or setting a performance budget
refs:
  - content/battle/scenarios/crush.json
supersedes:
  - D-OMKHUH23DAJ3PO62
---

# D-M3YZU7M3PKAOCSG2 Battle scale target: about 5,000 agents, gated in M0

## Context
Owner's kickoff answer `battle-scale`, 2026-12-19: about 5,000 agents on the field at once. The reference-machine question that this decision once left open is settled by the gates (D-BL4EQ7G7ZG3F3M3I) and the bench hosts (D-BVLTGV3LTDOXIAG7).

## Decision
Battles are designed for about 5,000 agents each, and M0 measures that scale against the gates.

## Why
2,000 was safer and 20,000+ needs aggregate simulation and GPU-driven rendering at much higher risk; 5,000 is clearly beyond the genre baseline while staying reachable with LOD.

## Consequences
LOD tiers and formations as the unit of navigation are expected. Battle size is set by the scenario (crush 5,000, crush_1k 1,000); B-SIMV2QWHUDVI2KM4 holds the idea of letting a server scale it.
