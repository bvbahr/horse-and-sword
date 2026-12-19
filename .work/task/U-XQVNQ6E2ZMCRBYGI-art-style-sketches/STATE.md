---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-19
success_criteria:
  - An art showcase scene frames infantry close-up, cavalry close-up, avatar eye-level battle line, and commander overview with worn medieval gear (helmets, shields, spears, swords, lances, banners)
  - At least five distinct art styles render cleanly in the OpenGL client from the same camera angles with real shadows, sky, ground, procedural faces, and material/shading contrast
  - Each style's 5,000-agent GPU frame time is measured on gpc21 alongside matched comparison screenshots
  - Comparison screenshots and a dert review sheet are published on the shelf for owner feedback, and all commits pass mise run check
---

# task/art-style-sketches

## Purpose
Prototype and compare distinct real-time OpenGL art styles for blocky rigid-part battles (6-block people, 8-block horses, worn gear, procedural faces, lighting, terrain, and atmosphere) in an isolated worktree so the owner can choose and steer a visual direction.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Implement the content-driven style system (shadow map, procedural sky, procedural ground, material/face/heraldry shaders, post-process outlines/grading) and five art style presets.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 Added surface metadata to rigid-block instances, medieval gear (helmets, shields, spears, swords, banners, lances, props), and the 5-angle art_showcase scenario.
