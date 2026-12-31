---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR
  - Claude (agent2)
created: 2026-12-31
success_criteria:
  - A hit on the player's own soldier in first person jolts the picture by up to 2 degrees up or down and 3 of tilt and settles in 0.18 s, as in the clip the owner chose
  - The options hold a switch that turns the jolt off, on by default, kept between runs; a kept file from before it still opens, each held by a test
  - In third person no mark tells what a blow did or what hit the player; the diamond over the player's soldier and the signs at the crosshair in first person are as before
  - In third person the camera starts as near as in the first two parts of third-person-signs.mp4, on foot and mounted, and the wheel still reaches the far view
  - mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass
---

# task/reaction-flashes-gate

## Purpose
Step 5 of `slice/s-body-reactions` (`U-6SKE3CVEM5GY7IKZ`): put into the game what the owner chose about the jolt, the signs at the crosshair, the marks over the soldier and the third-person camera.

## Scope
In: `first_person_kick` in `content/render/reactions.json` at the stronger numbers; an option of the player's to turn the jolt off (`client/options.pmr`, `client/choices.pmr`, `content/render/options.json`); the marks of `client/results.pmr` and `content/render/results.json` taken out of the game; the third-person camera's start in `content/render/cameras/follow_avatar.json`; their tests; the decision that replaces `D-F5DKX2I3LIIYXQX3`.
Out: the signs at the crosshair, which stay until there is sound; the turquoise diamond, which stays; the reactions of the bodies; sound; everything under `core/`.

## Context & constraints
- The owner on drive-calls/2026-12-30-hits-on-bodies (2026-12-31): `kick: stronger`, up to 2 degrees up or down, up to 3 of tilt, 0.18 s; `first-person-signs: until-sound`; `third-person-marks: closer-camera`, "Remove them and move the camera closer, as in the first two parts of the clip".
- In those two parts of the clip the camera started at `start_zoom` 0.1, some 5.2 m behind the soldier, against 0.3 and 8.8 m in the game. The wheel still zooms out to see the formations (`D-4V36OLH2HLC3LFL4`).
- A player's options live in one strict file that needs a default for files written before the option (`D-GRVDG3CFSUYPW372`). The jolt is the picture's alone (the decision "A hit on the player jolts the drawn picture and never the aim").
- Tests that hold the old state: a kick other than 0, 0 and 140 ms fails `reactions_test`; without the marks `results_test` and seven tests in `served_test` fail.

## Next
Built, reviewed by the lead and merged with main (`fc5dccdb`); the gates and the frame limits run. Then it lands, and the owner gets a clip with two questions: whether a hit in a press is clear enough without marks, and the tighter options page.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
