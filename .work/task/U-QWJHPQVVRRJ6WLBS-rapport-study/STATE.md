---
phase: finalize
owner:
  - BR
  - Astra
created: 2026-12-20
success_criteria:
  - A player can finish and replay through dert, meet distinct people and see past conduct change a later interaction.
  - Exercise reachable choices and the mobile layout; collect owner impressions without displaying relationship scores.
---

# task/rapport-study

## Purpose
Test whether a player can form rapport through remembered choices in a playable valley story.

## Scope
Standalone shelf game. No changes to the production game or M1. Use the approved face language and the seven-blanket study as starting material.

## Context & constraints
The worldbuilding cornerstone D-JE37QJWEUEGQUURT on worldbuilding-cornerstone asks what someone can experience. Use browser-local state only; no telemetry or account access. Separate authored fiction from the simulated trade.

## Next
Deliver the revised shelf story and close this standalone experiment.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf f2cc6b3 Seven Blankets: 5 hamlets, 15 original portraits, visits, refusals, promises, obligations and remembered choices. Tested the local shelf HTML in Chromium at 1100 and 360 px: 8 journeys, resets and all 15 reunion entries passed. Inspected desktop and mobile captures. Dert checked the after sheet and resolved both links; owner playthrough pending.
- BR felt attachment growing when Mira thanked the rider for speaking up for her. BR also found dialogue using knowledge the rider had not acquired confusing.
- Shelf 913dc82: tested unknown and learned facts, alternate leads and Mira’s acknowledgement in Chromium alongside eight journeys, resets and 15 reunion entries. Owner played via dert and replied in chat. Learning L-FFLTFOSBEMC6BDU7 captures the limits of this result.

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
- 2026-12-20 Verified dert render.html_scripts is true for shelf HTML (not drops). Use a self-contained client-side story with no network calls.
- 2026-12-20 phase execute → finalize
