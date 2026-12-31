---
phase: finalize
parent: U-LDNVVJPF4Y7B3LRW
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - The sky is drawn after everything else in the scene, only where nothing stands before it, and a style without ink has no outline target; a test fails when either is undone
  - Stills of all eight styles, by day and at midnight, match those of main but for at most 0.1 % of the pixels
  - render_gate_crush and the tiered bench are measured against main in turn on gpc21's card and on rob1's Radeon and Intel chips, and no median is worse than the noise
---

# task/sky-last-no-outline-target

## Purpose
Spare the card the sky that is painted over and the outline target that a style without ink never reads: the two smallest of the five speed changes (D-6MTCAUUJ7V3IRS4A), on their own and first.

## Scope
In: the order of the passes in client/render.pmr, the scene's targets, and what of the shaders goes with them
Out: every other speed change of the slice, and any change of the look

## Context & constraints
- The trial (P4 and P5 in graphics-cost/report.md on the shelf, `skylast` and `nog` in gfx-cost.patch beside it, to be read and not merged) saved 6.7 ms of 31.7 without the outline target on the Radeon, 2.1 of 18.2 on the HD 530 and 0.13 of 0.97 on the 3080 Ti, and 3.0, 1.0 and 0.05 with the sky last.
- The sky has to stand at exactly the far plane: at a depth of 0.9999 it covered the horizon in the trial.
- Nothing blended stands before the sky: blood in the air and flames are solid. Only the lying blood is blended. It is drawn on the ground before the blocks and writes no depth, but reaches 260 m on a field that is flat as shipped, so it never meets the sky; with `--relief-scale` a pool over a crest can lose a sliver to it.
- Since the trial the sky's shader leaves early below the horizon in the gritty styles, so the sky last saves less there than it did.


## Next
Built on branch sky-last, reviewed twice by another and approved, `mise run check` passed on bbe6f07a, landed as 818b4819; the campaign's session knows. Nothing is left.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 46e7b295, a9b3d3e5: the sky drawn last at the far plane itself, no second target for a style without ink. Two tests draw offscreen and count the samples written, one reads the composite's text; the coder undid nine parts in turn, among them the sky's place, its depth and its depth test, and a test failed each time.
- 0dbbe07a, 747b6ad5, d1d42db8 after the first review: the ink test looks for two outlines in the window's own pixels, one that only distances make and one that only normals do; 17 parts undone in turn, each with a failing test. The reviewer measured the outlines alike on three drivers (0.30 to 0.62 of the light beside them, 0.96 to 1.01 without ink) and each drawing test at 3 s on deb19's software driver with an empty cache, against GitHub's 10.
- Stills at 1920x1080, old against new: terrain_showcase, tod_lights_closeup and gore in all eight styles by midday and midnight, render_gate_crush in two, terrain_showcase in two styles on deb19's HD 630. No pixel differs, but for one pixel by one level in 4 of gore's 16 sets.
- Card time on rob1, 1920x1080, tiered, gritty_lowfi, two rounds that repeat within 0.7 %, median / p99 in ms, old to new: render_gate Radeon 39.2 / 58.3 to 31.2 / 50.8, HD 530 24.4 / 36.4 to 21.6 / 31.6; crush (its first 2400 frames) Radeon 106.5 / 239 to 96.8 / 227, HD 530 104 / 296 to 86 / 235.
- On the RTX 3080 Ti the 1920x1080 runs differ by up to 45 % either way between rounds, since its clock drops while it waits for a loaded host, and show nothing. At 3840x2160 with the clock recorded the crush's median is 1 % lower in each of three rounds at the same 780 MHz, and ink_banner, which keeps its outline target, is level.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning (L-P6QIGUPLTMG2LEIO): a query of samples written (GL_SAMPLES_PASSED) around a whole frame shows exactly what is painted over, and makes the order of passes testable without a picture
- [x] learning (into L-BM6U7JG3HRE555LW): on gpc21's card a frame at 1920x1080 cannot decide a small change on a loaded host, because the clock drops; draw at 3840x2160 and record the clock (extends L-BM6U7JG3HRE555LW or L-PUYFYANPURGO4E47)
- [x] learning (L-XCLXZZMEDDJ4JBTE): on Mesa's software driver a drawing test spends its time compiling shaders, and GALLIVM_PERF=nopt set inside the test nearly halves it; each test is a process of its own, so nothing leaks
