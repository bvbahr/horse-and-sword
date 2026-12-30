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
A coder works on branch `reaction-1p-tune-and-film`; then one review, the gates, and the owner's sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
