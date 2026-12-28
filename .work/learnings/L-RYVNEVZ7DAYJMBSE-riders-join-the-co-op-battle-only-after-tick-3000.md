---
date: 2026-12-27
read_if:
  - you benchmark, measure or inspect cavalry behaviour in the co-op scenario
refs:
  - content/battle/scenarios/coop.json
---

# L-RYVNEVZ7DAYJMBSE Riders join the co-op battle only after tick 3000

## Observation
In the shipped co-op battle scenario, mounted formations do not enter melee until after tick 3000.

## Why it matters
Any cavalry benchmark, contact count, or regression run on co-op that stops at or before tick 3000 exercises no horses at all and can falsely appear clean.
