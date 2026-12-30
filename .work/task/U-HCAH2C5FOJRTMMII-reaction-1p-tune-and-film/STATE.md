---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - When the player's own soldier is hit in first person the drawn picture can jolt by first_person_kick and settle within its recover time, while the aim, what is sent to the host and what a blow meets are the same to the bit; it ships at 0 degrees until the owner chooses
  - The kick starts only from the player's own fresh reaction, stays bounded under repeated hits and ends in the same place at any frame rate, each with a test that fails when it does not
  - The angles and times in content/render/reactions.json are tuned so that hit, blocked and miss read from the bodies alone at fighting distance with gore off, inside the bounds the pose tests hold
  - Clips of first and third person, on foot and mounted, gore off and on, without the result flashes and with the kick at 0 and 2 degrees are on a reviewed dert sheet, and the owner has judged them
  - mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass
---

# task/reaction-1p-tune-and-film

## Purpose
Step 4 of `slice/s-body-reactions` (`U-6SKE3CVEM5GY7IKZ`): tune the bodies' reactions on film, give a hit in first person an optional jolt of the picture, and put the clips before the owner, who then says whether the result flashes may go.

## Scope
In: `first_person_kick` as an offset on the finished view (`client/follow.pmr`, `client/stage.pmr` or where it fits), the numbers in `content/render/reactions.json`, the least a scripted run needs to film without the result marks, the clips and the sheet.
Out: `core/` and `content/battle/`; the mounted bearer's poses (`U-FBXKSOR4MSQDLKQC`) and the rider's turn (`U-HFDSPLPG6NMRSGQY`); removing the flashes and a setting for the kick, which are Step 5 after the owner's answer; sound.

## Context & constraints
- The eye does not sway, so that the crosshair stays true (`D-D3CZHTVLYVZBNKB2`); gore can be off, and the bodies must tell the result alone (`D-PVTOV3P2MKUUD6FJ`); the flashes stay until the owner lets them go (`D-F5DKX2I3LIIYXQX3`).
- A body reacts only to a blow that is fresh and that it was drawn to show (`D-MHBKBKCYZ3WV3V3R`); the kick starts from that same reaction.
- The weapon arm recoils outward (`L-6DHY73FRON6EBVX2`); the first-person clearance tests hold the angles.
- Design: `s-body-reactions-plan-REPORT.md` on the shelf's `m2-drive-handoff/`, sections 2.4, 4 and 5.2.


## Next
`reaction-1p-tune-and-film` (`cc426912`, pushed) is under independent review. Then main is merged in, the gates run on the merged code, and a reviewed sheet goes to the owner: do hit, blocked and miss read from the bodies alone, which kick (0, 2 degrees, or pitch 2, roll 3 and 180 ms), and may the result flashes go in first and in third person.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `cc426912`, from main `6ae6e0cf` (2026-12-30, the coder's figures, under review; clips, sheets of frames and logs in `gpc21:/scratch/agent2/horse-and-sword/U-HCAH2C5FOJRTMMII-coder1/`): the kick (`client/kick.pmr`) ships at 0 and turns only the drawn picture; the reaction logs of a real fight are the same to the byte with the kick at 0, 2 degrees and pitch 2, roll 3, 180 ms, in a 2 against 2 and among a thousand. 21 breakages, each caught by a test. `showing_s: 0` switches the result marks and the crosshair signs off from content. 45 clips. All gates pass on that commit; the code merged with main is not tested yet.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the kick belongs to the drawn picture and never to the aim
- [ ] backlog: a reaction that cuts another short drops the body to rest in one frame, about 16 degrees; with the longer times 29 % of the reactions in a press do so, against 22 % before. The cure is to start from where the body stands, as the kick does (the review says whether it belongs in this change)
- [ ] backlog: `attacker_checked` has one set of angles for all four blows, so a checked left or right blow reads weakly
- [ ] backlog: a chop stopped by a high guard is drawn through the guard into the chest before the reaction starts
- [ ] backlog: the player's own raised shield goes nearly black and covers much of the first-person picture
- [ ] backlog: the marker over the avatar stays with `--hud off`
