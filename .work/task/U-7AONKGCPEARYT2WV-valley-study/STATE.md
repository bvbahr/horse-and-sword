---
phase: execute
owner:
  - BR
  - Astra
created: 2026-12-20
success_criteria:
  - Show five settlements in a measured valley and compare an identical food shortfall under two crossing layouts.
  - Check travel and food accounting, share reproducible results and collect owner feedback on scale and next experiment.
---

# task/valley-study

## Purpose
Test a mental model of distance for a small pre-player settlement simulation.

## Scope
An isolated shelf experiment, not a production campaign implementation, M1 scope change or canonical scale. Art exploration paused.

## Context & constraints
The proposed 20 by 20 is interpreted as kilometres for this test. Distinguish terrain sampling, physical distance and travel time. Use the same initial conditions across scenarios. Keep outputs off the game branch.

## Next
Await the harvest review on how groups should respond to shortages; no mortality or production integration assumed.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 4b0646e: valley model, notes, map and validated review sheet. Eight 30-day runs passed route, daily ration balance and travel assertions. At six walking hours Reed misses 0 versus 96 rations; varying hours changes severity. No production scale adopted.
- Owner confirmed 20 × 20 km for the laboratory and chose site selection before fixed villages, leaving room for eventual nomads.
- Shelf dd999d1: inspected founding maps for seeds 7 and 12 and ran 100 paired 14-day searches with movement, site and population checks. In 91 pairs a group settled elsewhere; village count changed in only three. Searching is not a model of nomadism.
- Owner chose provisions, foraging and first-season harvests in the founding review.
- Shelf 3fedc70: replayed 497 settlements over three crop yields, checking each food ledger and paired outcomes. 67 ran short before harvest; 5 of those went short again at 80% yield. Three mobile groups only have 14 days of data. Inspected chart and validated sheet.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 rescoped task/valley-study → task/valley-study (parent U-JM45EQVSSFFE54JJ → none)
- 2026-12-20 Standalone exploratory task so the active project keeps its M1 scope cursor unchanged.
