---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A body that moves back and forth over 75 or 200 m does not change its form each time
  - At night a player at the far camera can tell their companies apart, or the owner has said it need not be so
---

# task/a-form-holds-at-its-edge

## Purpose
A soldier who stands about where one form of a body gives way to the next flickers between the two as he or the camera moves a little, and his company's cloth, twice as large in one of them, makes it plain to see.

## Scope
In: when a body changes its form by distance; pictures of the companies' cloths at night from the far camera, for the owner
Out: the distances themselves (B-VZDKRZFTAPB4UMOX, the owner's), the jump in the cloth's size, which the owner took (drive-calls/2026-12-25a-standards), and the sign of the selected company (U-FBJZPJOUGJMMULBR)

## Context & constraints
Promoted from B-NBNYWXNF7XVXGQGC. Six branches that wait for the owner touch client/pose.pmr, so the change there stays small. Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-form-holds.md.

## Next
In review (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-form-holds-review.md); merged when nothing at medium or above is left. Meets fallen-from-their-pose in client/pose.pmr, a-spear-stops-a-horse and selected-company-seen in client/stage.pmr. The night's pictures (gpc21:/scratch/agent1/horse-and-sword/scratch/form-holds/pictures/) go on the next sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- c00b448, by its author (raw output and tools gpc21:/scratch/agent1/horse-and-sword/scratch/form-holds/): a body swinging about an edge by up to 10 m changes its form once instead of 39 times; changes a second in a battle seen while walking: crush 36.0 to 25.4, co-op 26.3 to 24.2; undone within half a second 37 to 1 (bound none: missed by one body, as the camera swung); after a jump of 300 m none is wrong beyond the band; pose -0.10 ms and frame -0.135 ms over 12 pairs, inside the noise; blocks -3 %. check, smoke, net:hash (unchanged) pass, save:resume on the commit before.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
