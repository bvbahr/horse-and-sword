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
Await valley sheet on the interpretation of 20 by 20 and the first decision inhabitants should make.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 4b0646e: valley model, notes, map and validated review sheet. Eight 30-day runs passed route, daily ration balance and travel assertions. At six walking hours Reed misses 0 versus 96 rations; varying hours changes severity. No production scale adopted.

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
