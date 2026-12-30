---
phase: finalize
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
Lands as it is, with main merged in. What the owner chose about the jolt, the signs and the camera is Step 5 of the slice.

## Evidence
- Landed on main as `a2955947` (2026-12-31); `mise run check` on `98566f08`, the branch with main merged in, says it may go to main.
- The owner on drive-calls/2026-12-30-hits-on-bodies (2026-12-31): `bodies-read: keep`; `kick: stronger` (2 degrees up or down, 3 of tilt, 0.18 s); `first-person-signs: until-sound`; `third-person-marks: closer-camera` (the marks go and the camera moves in, as in the first two parts of `third-person-signs.mp4`).
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `cc426912`, from main `6ae6e0cf` (2026-12-30, the coder's figures, under review; clips, sheets of frames and logs in `gpc21:/scratch/agent2/horse-and-sword/U-HCAH2C5FOJRTMMII-coder1/`): the kick (`client/kick.pmr`) ships at 0 and turns only the drawn picture; the reaction logs of a real fight are the same to the byte with the kick at 0, 2 degrees and pitch 2, roll 3, 180 ms, in a 2 against 2 and among a thousand. 21 breakages, each caught by a test. `showing_s: 0` switches the result marks and the crosshair signs off from content. 45 clips. All gates pass on that commit.
- Independent review of `cc426912` (2026-12-30): approved, nothing at medium or above. The aim is untouched, and at 0 nothing changes. Two gaps in the tests are closed in `baeaa1a0`: a picture hit many times comes to rest, and the camera is jolted the way the one it is seen from was hit. The six breakages of those places are each caught.
- Gates on `f293fc8e` (2026-12-30): `mise run check` "may go to main", smoke 10 of 10, `net:hash`, `pomar check` for linux, macos and windows, fmt, line starts, reuse and `dp check` pass. A first run at load 150 failed on one test's 30 s and on smoke's frames of 20 s; the test takes the same 5.1 s of processor time on main.
- What the review found on film: hit, blocked and miss read from the bodies in first person and from near in third person, but not at the shipped camera distance nor in a press; without a kick a hit on oneself is not plain.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] D-R6THV443PIAGBKH4: decision: the kick belongs to the drawn picture and never to the aim
- [x] B-62254HR2KX2H67IT: backlog: a reaction that cuts another short drops the body to rest in one frame, about 16 degrees; with the longer times 29 % of the reactions in a press do so, against 23 % before, though the big cuts are as many as they were (407 against 401 of 3,022 reactions). It is older than this change, so it is a task of its own. The cure is to start from where the body stands, as the kick does
- [x] B-62254HR2KX2H67IT: backlog: `attacker_checked` has one set of angles for all four blows, so a checked left or right blow reads weakly
- [x] with the contact slice U-52SSQNBTD6VKASUS: backlog: a chop stopped by a high guard is drawn through the guard into the chest before the reaction starts
- [x] B-WEPCU5L22UP5WIXD: backlog: the player's own raised shield goes nearly black and covers much of the first-person picture
- [x] B-WEPCU5L22UP5WIXD: backlog: the marker over the avatar stays with `--hud off`
- [x] goes into the unit of Step 5: backlog: Step 5 has tests to change along with the numbers: a kick other than 0, 0 and 140 ms fails `reactions_test`, and `showing_s: 0` fails `results_test`, seven tests in `served_test`, and for the crosshair one in `crosshair_test`
