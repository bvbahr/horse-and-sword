---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - gritty_lowfi is the default look and the ground is flat (relief_scale 0) while the sim is flat; the sim's positions sit on the drawn ground
  - The avatar mark, the telegraph, the fight marks, march flags and plates, the controls card and the crosshair are drawn and readable in gritty_lowfi, shown in shots of a coop battle
  - The render gate holds on gpc21 with the merged renderer (frame p50 within 16.7 ms, p99 within 33.3 ms, D-BL4EQ7G7ZG3F3M3I); turd1's figure comes from the owner's run
  - The art branch's uplink ack overflow (B-JUUCNX2F22CDBP53, harvested on the branch but not on main) is checked against main's client/served.pmr and fixed if it applies
  - check, smoke, net:hash and save:resume pass
---

# slice/s-art-merge

## Purpose
The game is drawn in the gritty_lowfi art (D-ZH3RZGOSY5JDPI3L), which the owner merged in PR #2, with every play signal M1 and free look added still readable in it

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
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
