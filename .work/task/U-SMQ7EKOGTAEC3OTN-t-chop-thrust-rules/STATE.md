---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'A blow aims high or low (content names them); each weapon in content offers some of them as its blow kinds: a sword chops high and thrusts low, a spear thrusts high (overarm) and low (underarm), an axe without a spike only chops high; the four old directions are gone'
  - Looking up past a content threshold aims the next strike or guard high, otherwise low; the direction keys are gone from controls.json and the card
  - A blow winds up 300 ms (content); a guard is held only while its input is held and drops when it is let go
  - Soldiers see the guard they face and, by a content chance, strike the open aim; the kill pace is content
  - check, smoke, net:hash and save:resume pass (with protocol and save versions bumped if their layouts change), and melee's tests cover the new aims, the weapon offers and a dropped guard
---

# task/t-chop-thrust-rules

## Purpose
The melee rules and controls become chop and thrust aimed by the view's pitch, with a 300 ms wind-up and guards that drop, so s-chop-thrust's bodies have the new blows to draw

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
A Sonnet coder works it in a worktree.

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
