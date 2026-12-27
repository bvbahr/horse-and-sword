---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A body that moves back and forth over 75 or 200 m does not change its form each time
  - At night a player at the far camera can tell their companies apart, or the owner has said it need not be so
awaiting: owner
awaiting_since: 2026-12-26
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
Hold: Merged. The owner says whether the standards must be told apart at midnight from the far camera (cloths-by-night on drive-calls/2026-12-26f-on-the-screen)

On the answer: later goes to the backlog with the night battles, now is a small change of the cloth's shading by night, leave ends it; then close. The waiting branches fallen-from-their-pose, a-spear-stops-a-horse and selected-company-seen meet this change as they merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- c00b448, by its author (raw output and tools gpc21:/scratch/agent1/horse-and-sword/scratch/form-holds/): a body swinging about an edge by up to 10 m changes its form once instead of 39 times; changes a second in a battle seen while walking: crush 36.0 to 25.4, co-op 26.3 to 24.2; undone within half a second 37 to 1 (bound none: missed by one body, as the camera swung); after a jump of 300 m none is wrong beyond the band; pose -0.10 ms and frame -0.135 ms over 12 pairs, inside the noise; blocks -3 %. check, smoke, net:hash (unchanged) pass, save:resume on the commit before.
- c00b448 merged with main, by an independent reviewer (gpc21:/scratch/agent1/horse-and-sword/scratch/form-holds-review/): no body gets another's form in 9,000 random frames with views missing, culled, reordered or numbered past the tracks; a man who falls at 72 m is laid once, near; the swing changes a form once, a jump of 300 m leaves none wrong; walked crush 36.0 to 25.35 changes a second, undone within half a second 33 to 1, the one a man who fell at 74 m; check, smoke, save:resume pass, net:hash 0x62f4b749f8746e51. Cost: no difference shown (40 pairs, pose p50 -0.05 ms, least +0.001 ms), so the author's 0.10 ms saved is not claimed. Not seen: a real card, a served client with blocks missing.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a body gives up the nearer form at the edge and takes it again only further in (D-NRFT3A4UULMG3KS5)
