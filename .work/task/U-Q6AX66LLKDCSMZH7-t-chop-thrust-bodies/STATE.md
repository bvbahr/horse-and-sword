---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'Poses in content for each weapon''s blows (sword chop and thrust, spear overarm and underarm thrusts, axe chop) and the high and low guards: wind-up, strike landing on the blow''s tick, recovery'
  - Guards move less than s-blow-poses' and the shield's face stays within 20 degrees of the front, the high and low guards keeping s-blow-poses' positions
  - The telegraph bars and guard plates are no longer drawn, and their code and content are removed
  - Shots from close and from the follow camera of each blow and guard, and the render gate holds on gpc21
  - The owner judges the look on a sheet, which also asks whether looking up for overarm and down for underarm is how they meant spears
---

# task/t-chop-thrust-bodies

## Purpose
The new blows and guards read from the fighters' bodies, and the telegraph bars and guard plates go

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Starts once t-chop-thrust-rules (U-SMQ7EKOGTAEC3OTN) is merged: it names the aims and blow kinds the poses are keyed by.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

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
