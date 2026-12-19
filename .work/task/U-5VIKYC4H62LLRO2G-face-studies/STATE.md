---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - Astra
created: 2026-12-19
success_criteria:
  - Compare original face textures at portrait and reduced scale on a dert sheet.
  - Capture owner feedback on which direction to develop.
---

# task/face-studies

## Purpose
Explore gruff, low-resolution warrior faces on the six-block figure without changing the client or the parallel gear study.

## Scope
In: original texture studies and owner review on dert.
Out: game integration and gear.

## Context & constraints
Fixed square front of the head block; procedural texture per D-2LJ2I6WHLDORPTKO.


## Next
Close with the owner’s art direction recorded.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Checked the face-studies dert sheet and inspected nine generated 16 × 16 portraits, reductions and three six-block front views using content/render/bodies.json proportions.
- Owner chose C on the face-studies sheet: “weathered is really good. It’s a nice level of detail”. Use that density throughout the next study, not just for veterans.
- The ranks sheet crosses six feature sets with three grooming masks at a fixed palette. Cheek and jaw marks still look alike at 24 pixels.

- Owner chose keep on the ranks sheet: no further exaggeration. Shelf commits 25c8320 and 5f0a34c preserve the two reviews.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: D-C56RD5VX7RJ525IP records both owner choices.

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 phase execute → finalize
