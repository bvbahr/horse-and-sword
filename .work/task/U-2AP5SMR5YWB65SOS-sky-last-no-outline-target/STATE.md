---
phase: execute
parent: U-LDNVVJPF4Y7B3LRW
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - The sky is drawn after everything solid and before everything blended, only where nothing stands before it, and a style without ink has no outline target; a test fails when either is undone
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
- What is blended (blood in the air, flames, whatever else) needs the sky behind it already, so the sky comes after the last solid pass and before the first blended one.
- Since the trial the sky's shader leaves early below the horizon in the gritty styles, so the sky last saves less there than it did.


## Next
A coder builds it on branch sky-last; then a review by another, the measurements on the three cards, `mise run check` and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
