---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - While held, the avatar's guard follows the look between high and low, with a content deadzone (hysteresis around the aim threshold) so a small look does not switch it; the next blow's aim uses the same rule
  - A soldier raises its guard at the aim it reads from a foe's wind-up, holds it for a content time, then lowers it; a later read raises it again
  - Tests cover the deadzone and the soldier's guard dropping; net:hash, save:resume (if the hold needs saved state, it is saved and protocol/save bump), check and smoke pass
  - Kill pace on the co-op battle (3600 ticks) before and after is reported
---

# task/guard-feel

## Purpose
Guards behave as the owner settled: yours follows your look with a deadzone, soldiers' rise on the wind-up and drop after a while

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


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
