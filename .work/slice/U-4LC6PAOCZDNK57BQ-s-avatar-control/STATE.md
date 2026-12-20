---
phase: finalize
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
Review, then the owner judges the feel at slice 4 (s-melee-probe).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Steering: client/avatar.pmr presses each frame's input into core/net/predict and draws the avatar at the
  prediction (`Predictor.ahead`), the host's word reconciling it (client/served.pmr `hear`). A scripted run
  (render_gate_follow, seat formation 0 member 1150) moved the avatar with each leg of the script; at member 0 it
  died in the first seconds of the crush and stood still, as a dead avatar should. A fallen avatar is drawn from the
  snapshots, not the prediction. On the join path a scenario seat other than the joined hosting's first seat is
  refused at startup (`SeatNotHosted`), checked against a running server.
- Follow camera: content/render/cameras/follow_avatar.json and content/render/controls.json, read through the strict
  reader with ranges. Screenshots (evidence, not a sign-off) in /scratch/agent2/horse-and-sword/U-4LC6PAOCZDNK57BQ/shots/,
  1600x900: shot-6.0s over the shoulder in the crowd, shot-15.0s turning, shot-30.0s the command view of the formations.
- `mise run smoke` passes, with the follow run added; its script walks from 0 s, so the 60 smoke frames steer the
  avatar through the prediction.
- Render gate with the camera following the avatar, gpc21 (16 CPUs, RTX 3080 Ti), release client, 1920x1080
  offscreen, `client-release --bench --scenario render_gate_follow`, two runs each; provisional, as the CPU is shared:

  | detail | frame p50 / p99 ms | load before → after | GPU before |
  |---|---|---|---|
  | tiered | 1.77 / 3.03 | 10.31 → 12.26 | 464 MiB, 100 % |
  | tiered | 1.79 / 3.16 | 12.26 → 12.61 | 458 MiB, 100 % |
  | full | 2.48 / 3.80 | 12.61 → 11.99 | 458 MiB, 100 % |
  | full | 2.45 / 3.68 | 11.99 → 12.70 | 209 MiB, 41 % |

  Gate 16.7 / 33.3 ms holds by a wide margin. The GPU's 100 % before a run is nvidia-smi's sample right after the
  previous run. These were taken under load about 12 and before the script's idle leg moved from the start to 8 s;
  a quiet re-run on gpc21 is owed. content/bench/benches.json gains render-gate-follow (tiered only) as an extra
  periodic gate; the gate of record stays render-gate-crush (D-4RELTDOUQEOXWSWY). Full detail above was run by hand.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: the own avatar looks like any other agent of its unit; it needs a look of its own (the milestone's look criterion, slice 10)
- [x] backlog: keys are fixed in client/controls.pmr; rebinding them is a player setting the client lacks
- [x] backlog: an avatar seated in the front rank of the crush dies within seconds and then cannot steer, which is why render_gate_follow seats member 1150, in the rear ranks of formation 0; seating and the avatar's fate in a formation belong with orders (slice 6)
- [x] backlog: correctness, our design: core/battle/sim's steer skips dead agents, so their next_x/next_y/next_vel are never written, while resolve swaps the current and next buffers every tick; a corpse alternates each tick between its last two positions and velocities (confirmed by reading sim.pmr steer and resolve, not by a run). Dead agents should carry their state over, or have their velocity zeroed
- [x] backlog: a client that joins a host by port takes the hosting's first seat and refuses a scenario seated elsewhere; s-join (U-QTPFPC4R5OD27VSN) sends the seat at join, after which the check and the client's --hosting go
- [x] decision: a camera document under content/render/cameras now requires `"kind"` ("path" or "follow"); a mod's camera without it is refused at load
- [x] learning: friction, language: pomar refuses to narrow an enum through a pointer, so a camera's mutable state had to leave its tuning (follow::Chase beside follow::Follow); `own` is a keyword and cannot name a variable

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 avatar steering, follow camera and the follow render gate built and measured
- 2026-12-20 review round: merged main, fallen avatar drawn from snapshots, join-path seat refused, smoke steers
- 2026-12-20 phase execute → finalize
