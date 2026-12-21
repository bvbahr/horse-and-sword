---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - melee.json has a lance weapon whose high and low blows are thrusts, and the horseman's unit carries it
  - The lance rig poses those thrusts; the follow shots show it
---

# task/horseman-lance

## Purpose
The horseman fights with the lance it is drawn with, thrusting high and low

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-XZOR64LJ37IJDHAD The horseman fights with a lance: thrusts high and low

### Why
TODO: the need or problem, and who has it.

### Done-when
- melee.json has a lance weapon whose high and low blows are thrusts, and the horseman's unit carries it
- The lance rig poses those thrusts; the follow shots show it

### Notes
The owner, drive-calls/2026-12-21a-chop-thrust: give the horseman a lance in the rules (it is drawn with one but fights with the sword, so the lance rig chops). Part of s-chop-thrust (U-5JVKJNCUZX2FWDCV), after t-strafe-stance merges, since both change content/battle/melee.json. A sim change: net:hash and saves move. Couched lances are B-3G3MYWJ3FFC35SHS, later.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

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
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
