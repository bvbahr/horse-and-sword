---
phase: initialize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
awaiting: owner
created: 2026-12-20
success_criteria:
  - While a blow is cocked or the guard held, the avatar faces the view's yaw, and WASD moves it forward, back and sideways relative to that facing; otherwise it turns to where it walks, as now
  - The host judges a blow by the facing the player had, as the owner's sheet settles (hold-to-cock, front arc, speed)
  - Other players see a strafing avatar face where it aims
  - check, smoke, net:hash and save:resume pass; protocol and save versions move if the wire or save changes
  - The owner plays it
---

# task/strafe-stance

## Purpose
From the owner's playtest (2026-12-20): while a blow is cocked or the guard is up, the avatar faces where the player aims and WASD strafes, so a player can dodge while attacking as well as block.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Waiting on the owner's sheet drive-calls/2026-12-20q-strafe (hold-to-cock, facing, front arc, speed); then brief a coder after t-chop-thrust-bodies merges, since both touch client controls and poses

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
