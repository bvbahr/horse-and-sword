---
phase: finalize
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
Landed as `f428c486`. The owner's two questions, whether a hit in a press is clear enough without marks and how the options page reads, are the slice's.

## Evidence
- Criterion 1: `client/kick_test.pmr` (the shipped numbers, 2 degrees, 3 of tilt and 0.18 s; at rest again in time; hits in a row neither pile up nor make the picture jump).
- Criterion 2: `client/choices_test.pmr` (on until turned off, kept between runs, a file from before the switch opens), `client/ui/options_test.pmr` (it is on the page) and `client/run_clock_test.pmr` (a jolt in the running client, on and off).
- Criterion 3: `801f4be4` and `fc5dccdb` took the marks and their content out; `client/served_test.pmr` now tells results by the bodies.
- Criterion 4: `client/camera_test.pmr` (starts 5.2 m behind; the wheel goes from 4 to 55 m).
- Criterion 5: landed together with `U-S7CIYEA4G35ZRLLO`. On `378dac95` (2026-12-31) `mise run check` "passed, and may go to main"; pomar check for linux, macos and windows, fmt, line starts, reuse, dp check, `net:hash`, `save:resume` and the smoke on deb19 all exit 0.
- Frame gate on `fc5dccdb`, p50 / p99 in ms against limits of 16.67 / 33.30: render-tiered 3.40 / 7.65, render-gate-follow 8.44 / 16.10, render-gate-crush 9.48 / 20.79.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
