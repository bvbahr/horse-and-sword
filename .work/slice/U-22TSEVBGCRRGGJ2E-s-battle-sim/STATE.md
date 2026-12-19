---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents in formations run headless at 30 Hz within 8 ms p99, measured on deb19
  - The report separates language-caused cost from design cost, naming any hot loop moved to C
---

# slice/s-battle-sim

## Purpose
Measure whether 5,000 agents in formations on a flat field can be simulated headless at a 30 Hz tick. This is the sim half of the scale gate, and the sim the netcode spike builds on.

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
- 2026-12-19 initialized
