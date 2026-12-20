---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Content-driven idle motion parameters and profiles live in content/render/idle.json with strict load validation and zero silent fallbacks
  - Posing supports deterministic sparse cooldown-slot idle beats, skewed per-agent personality, optional 2D+t simplex probability/sway modulation, and post-halt settling without breaking fight poses or far-tier budget
  - Side-by-side looping MP4 clips on a dert review sheet cover distribution A/B (frozen vs direct simplex vs sparse+simplex), restraint levels, close-up motion vocabulary + post-halt settle, and regulars vs levies
  - mise run check passes and 5,000-agent headless gpc21 bench confirms posing stays inside the 60 fps budget
  - Owner answers the review sheet and chosen scope is applied or cleanly handed off
---

# task/idle-motion

## Purpose
Explore soldier and formation idle motion (breathing, head glances, weight shifts, weapon/shield fidgets, post-halt settling, and regulars vs levies) with content-driven distributions and dert video clips for owner review.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Build study scenarios and cameras (company distribution A/B, restraint levels, close-up motion vocabulary + post-halt settle, regulars vs levies) and capture looping 30 fps MP4 clips.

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
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Implemented content-driven idle motion engine (client/idle.pmr, content/render/idle.json), hierarchical idle posing in client/pose.pmr, clip frame numbering in client/stage.pmr, and idle part tags on soldier bodies; mise run check passed (39 core + 24 client tests).
