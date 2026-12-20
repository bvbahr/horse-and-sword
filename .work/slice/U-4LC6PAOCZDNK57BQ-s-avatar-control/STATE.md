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
In: keyboard and mouse steering of the own avatar through core/net/predict, the host's word correcting it; a follow
camera the player can zoom from over the shoulder out to a command view; movement and camera tuning as content; a
scripted follow run for the render gate
Out: melee (s-melee-probe), orders from the client, joining a remote host, a distinct look for the own avatar

## Context & constraints
The host already takes one input a tick and answers with the avatar's state and input ack in each snapshot's
header; the client only had to read, send and predict. s-headless-host is moving hosting into one tick function at
the same time and shares client/served.pmr, so this slice keeps to the client's input, prediction and camera path.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Measure the follow camera's render gate on gpc21 and take the screenshots.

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
