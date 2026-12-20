---
created: 2026-12-20
---

# B-2ULRNEDME634J4EI Stop corpses flipping between their last two positions each tick

## Why
TODO: the need or problem, and who has it.

## Done-when
- a dead agent's position and velocity stay the same from tick to tick

## Notes
core/battle/sim's steer skips dead agents, so their next position and velocity are never written, while resolve swaps the current and next buffers every tick: a corpse alternates between its last two positions and velocities. Confirmed by reading sim.pmr steer and resolve, not by a run. Found in U-4LC6PAOCZDNK57BQ.
