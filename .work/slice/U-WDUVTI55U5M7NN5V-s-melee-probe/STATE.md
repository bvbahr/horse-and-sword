---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - Under M0's link (8 players, 100 ms round trip, 20 ms jitter, 1 % loss) the net bench reports, on deb19, own blow input to its result shown at p50/p99 and enemy blow shown to block accepted at p50/p99, against the 200 ms budget
  - The melee rules (directions, four by default; which block stops which blow; wind-up; agents' direction weights and read chance) are content, rejected at load if bad
  - 'Every draw is a pure function of battle seed, tick and agent id: the state hash is the same at 1 and 4 threads'
  - It runs as a mise task; the numbers and the command are in Evidence
---

# slice/s-melee-probe

## Purpose
Measure directional melee under option a (own swing predicted, hits and blocks rewound to the player's view tick) inside the net bench, before anything builds on it; slice 4 ports it (D-FS6BUG4M7H6CJYBH, D-FGZVB444O5T66XOK)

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
- 2026-12-20 melee rules are content (content/battle/melee.json) and every blow, agents' included, goes through core/battle/melee.pmr and sim::land; the hash matches at 1 and 4 threads
- 2026-12-20 the net bench's `melee` model (mise run bench:melee) plays the probe over the simulated link
