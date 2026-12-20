---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - claude
created: 2026-12-20
success_criteria:
  - a dead agent's position and velocity stay the same from tick to tick
---

# task/t-still-corpses

## Purpose
A dead agent stays where it fell, so the corpses players see in M1's battle do not jitter

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-2ULRNEDME634J4EI Stop corpses flipping between their last two positions each tick

### Why
TODO: the need or problem, and who has it.

### Done-when
- a dead agent's position and velocity stay the same from tick to tick

### Notes
core/battle/sim's steer skips dead agents, so their next position and velocity are never written, while resolve swaps the current and next buffers every tick: a corpse alternates between its last two positions and velocities. Confirmed by reading sim.pmr steer and resolve, not by a run. Found in U-4LC6PAOCZDNK57BQ.


## Next
Review, then merge.

## Evidence
- Before, a 200-tick crush run: corpse 0 alternated every tick between (99.92881, 14.515344, v -0.0759, -0.3032) and (99.93134, 14.525451, v -0.0228, -0.3238). After: x 99.92881, y 14.515344, velocity 0, 0 on every later tick (a run of the sim itself, one thread).
- The digest and net:hash skip dead agents, so both are unchanged: crush 600 ticks 0x92deac97855cdd2b at 1 and 4 threads before and after; net:hash 300/600/1200 ticks 0xb2fea35a60a3dc1a, 0xfb7395b1f72ffeae, 0x602cec3f10da792a before and after.
- bench:battle crush, 1 thread, deb19 (load 0.2), three runs each, main vs this: p50 3.19-3.24 ms vs 2.72-2.73 ms; p99 4.62-4.73 ms vs 3.94-3.98 ms; gate 8 ms.

## Harvest
- [x] learning: correctness (our design): world::digest skips dead agents, so it could not see the corpse flip; a state that outlives its agent is outside every digest and checkpoint
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 steer carries a fallen agent over, velocity zeroed
- 2026-12-20 phase execute → finalize
