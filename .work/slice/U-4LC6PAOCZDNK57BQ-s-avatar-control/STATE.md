---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'The client steers its own avatar: input is read and shown in the same frame through the existing predictor, and the host''s snapshots correct it'
  - A camera follows the own avatar; movement and camera tuning are content
  - The render still holds 16.7 ms at p50 and 33.3 ms at p99 on gpc21 with the camera following the avatar (provisional on the shared host)
---

# slice/s-avatar-control

## Purpose
The player steers their own avatar on foot through the existing predictor, with a camera that follows it

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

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
