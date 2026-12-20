---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - claude
created: 2026-12-20
success_criteria:
  - a dead agent's position and velocity stay the same from tick to tick
---

# task/t-still-corpses

## Purpose
A dead agent stays where it fell, so the corpses players see in M1's battle do not jitter

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-2ULRNEDME634J4EI Stop corpses flipping between their last two positions each tick

### Why
TODO: the need or problem, and who has it.

### Done-when
- a dead agent's position and velocity stay the same from tick to tick

### Notes
core/battle/sim's steer skips dead agents, so their next position and velocity are never written, while resolve swaps the current and next buffers every tick: a corpse alternates between its last two positions and velocities. Confirmed by reading sim.pmr steer and resolve, not by a run. Found in U-4LC6PAOCZDNK57BQ.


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
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
