---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - In first person a player sees at a glance whether their blow hit or was stopped, at the moment third person tells it
  - It hides nothing of the man aimed at that matters, and is not taken for the way of the next blow
  - The owner has seen it and is content with it, or has chosen to go without
---

# task/own-blow-told

## Purpose
A player who fights from the avatar's eyes cannot tell a hit from a stopped blow: the bar that says it hangs over their own head. The playtest asks whether players can read the melee, so they must.

## Scope
In: the outcome of the player's own blow in first person, at the crosshair
Out: third person, where the bar stays (D-F5DKX2I3LIIYXQX3); bodies that react and sound (B-VIBGCA6F5CZFJUB4); what is told of blows that strike the avatar

## Context & constraints
Taken out of B-6MMXGWCM22E2MNNM. The owner wants the fewest markers (D-L4D3JETRYKL32WPX), so the look is theirs to judge. Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-own-blow-told.md.


## Next
Built on branch own-blow-told (bba1f22, pushed); an independent review runs (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-own-blow-told-review.md); then the pictures go on a sheet for the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- bba1f22, by its author (raw figures gpc21:/scratch/agent1/horse-and-sword/scratch/own-blow/): at the crosshair a hit shows four red wedges, a stopped blow a pale shield, a miss nothing. The signs share at most 7.8 % of their pixels (bound 10), cover at most 0.21 % of a man at 1.5 m (bound 1), come and go in the same frame as the bar in third person over 26 blows at 0 and 100 ms. A mark on the man struck, tried in pictures, was hidden by his shield or the own arm as the blow landed in two of three. Missed: the sign takes about 9 microseconds a frame against the crosshair's 6 to 7, for 0.6 s. check, smoke, net:hash (unchanged) and save:resume passed.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: in first person the own blow is told at the crosshair and not on the man struck, whom his shield or the own arm hides as it lands
