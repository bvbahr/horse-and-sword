---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - In a run someone plays or watches, the clock that bodies are posed by runs on without a jump for as long as the battle does, whatever the length of the scene's script or camera path, on every battle feed (observed, served and joined), also paused; it starts again only with a battle that starts over
  - A staged army scene still loops as before in a watched run, with its fallen, blood and forms fresh at each start; benches, shots and fixed runs play the scenes they played
  - 'A test drives a watched battle past the end of its scene''s length and fails on the old clock: no body''s forms or glide are forgotten and the pose clock does not go back; a second one shows that a real restart of the battle does forget them'
  - mise run check, pomar check for linux, macos and windows with --deny-warnings, pomar fmt --check, check-line-starts, reuse lint --lines and dp check pass
---

# task/battle-clock-runs-on

## Purpose
Keep the clock that bodies are posed by running for as long as a battle does. `client/stage.pmr` wraps it at the length of the scene's script or camera path in every run someone plays or watches, also when a live battle goes on, so at that moment every body forgets its form and its glide, and with the body reactions (`U-J6HJXFI5URRIX3N6`) every survivor who was ever hit would flinch again at once.

## Scope
In: how `client/stage.pmr` makes the clock of a frame, what it and its feeds (`client/{main,observer,scenario}.pmr`) take from it, their tests.
Out: `client/{pose,reactions}.pmr` and everything else the branch `reaction-schema-and-pose` changes; the simulation and the wire.

## Context & constraints
- Found by the verification of the body reactions (shelf, `m2-drive-handoff/U-J6HJXFI5URRIX3N6-astra-verify1.md`, first open finding). The fault is older than that change and lies outside its files, so it is mended here and lands first.
- The wrap is right for a staged army, which plays its scene again; a battle does not start over because its script has run out.
- A camera path in a watched battle may still loop; the battle's clock may not follow it.

## Next
Delivered; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Landed as f49a0b5d. Every body's clock is stage::Now.run_s: test_the_bodies_of_a_watched_battle_outlast_its_scene, test_a_battle_that_starts_over_forgets_its_bodies, test_a_staged_army_starts_over_with_its_scene (client/run_clock_test.pmr) and a kill at 0 s (client/stub_test.pmr); the first and the third fail on the old clock. Watched runs of every feed under xvfb: the clock never went back, and the observer started over twice, on R and on N.
- All gates and the ten runs of mise run smoke passed on fe66b7ef; the 31 shots of idle_halt, observe_1v1 and gore are as on main but for one pixel by 1/255 in three. Independent Claude review: one medium (no test from a restart to the forgetting), mended in 3dff67bf..75102ed8 and verified with 24 deliberate breaks.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: D-3DAICTGVXJP2EDJD
- [x] learning: L-OY2KE3IWU7Z2M4W6
- [x] backlog: B-O5HWMMXXPPPED42L, and B-3Z6FXG2NH7BMWX57 for the settling after a minimised window
