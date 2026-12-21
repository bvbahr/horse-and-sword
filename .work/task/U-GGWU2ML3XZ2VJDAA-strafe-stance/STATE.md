---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - While a blow is cocked or the guard held, the avatar faces the view's yaw, and WASD moves it forward, back and sideways relative to that facing; otherwise it turns to where it walks, as now
  - Strike draws back on press, stays cocked while held (dropped after 5 s, or by raising the guard), and swings on release, landing at the later of 300 ms after the press and 200 ms after the release, at the aim held at release
  - Every blow, avatars' and soldiers', hits only within its striker's 120-degree front arc as it faced when its wind-up began, and a raised guard stops only blows from that arc (content values)
  - While cocked or guarding a footman moves at 0.8 of a run (its own content value); mounted, the horse turns to where it goes and the rider's arc follows the camera only within a clamped torso turn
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
Owner answered drive-calls/2026-12-20q-strafe (D-2TVDGNTQUKDEOZSP). Brief a coder once t-chop-thrust-bodies merges: both touch client controls and poses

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
- 2026-12-20 owner answered the strafe sheet; decision D-2TVDGNTQUKDEOZSP; backlog B-OWVAOEYG3K3XGGDS (contact hits), B-DWOTJ6AUMZ7TTODA (phalanx), B-LAUSP74POXC4JWN3 (attributes and skills)
- 2026-12-21 phase initialize → execute
- 2026-12-21 owner answered drive-calls/2026-12-21b-strafe-arc: arc at release (decision amended), turn rate for everyone as its own task (backlog)
