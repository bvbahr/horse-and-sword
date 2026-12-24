---
date: 2026-12-24
read_if:
  - you change what happens after a client or a host stood still
refs:
  - dev/smoke-resume.sh
---

# L-JZI3HGU4GTKKOUK7 A stall is judged by trials of real processes, with the host's tick and the shown tick logged each frame

## Observation
Stopping one process with SIGSTOP and logging each frame the host's tick, the tick shown and the avatar's place found what no test had: for two frames after a stall of 20 s the avatar and the camera stood 71 m away. It also told apart rules for the view's clock that looked alike in tests.

The time the view stands overstates what a player sees standing: soldiers already stop `extrapolation_ms` past the newest state, whatever the view does.

## Why it matters
Compare the two clocks on the same simulated arrivals for poor links, and trials for stalls; either alone passed a rule that the other refused.
