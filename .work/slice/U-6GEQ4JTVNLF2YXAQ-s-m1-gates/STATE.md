---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - sim within 8 ms at p99 on deb19 at 1 thread on the co-op scenario, with the per-agent melee state's cost stated (memory and time against main before melee)
  - render on gpc21 with its own host within 16.7 ms at p50 and 33.3 ms at p99 on the co-op scenario (D-BL4EQ7G7ZG3F3M3I)
  - serve in real time on deb19 with 8 seated bot clients on another host counts 0 late_ticks over the gate's window
  - the gate's committed sim bench covers the co-op scenario, so later merges trend it (the render gate's record stays crush-only, per the owner's audit answer of 2026-12-20)
---

# slice/s-m1-gates

## Purpose
M0's gates hold on M1's scenario with avatars, the AI and directional melee in the tick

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
