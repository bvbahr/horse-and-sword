---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - "The per-tick work of an agent is defined and reported: formation steering, separation, targeting and melee resolution"
  - "Agents are kinematic and are not Box3D bodies"
  - "5,000 agents run headless at 30 Hz within 8 ms p99 on deb19, reported at 1 thread and at 4 threads"
  - "Whether the sim needs a job system is answered, given that pomar workers cannot create arenas of their own"
  - "The report separates language-caused cost from design cost, naming any hot loop moved to C"
  - "Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design"
---

# slice/s-battle-sim

## Purpose
Measure whether 5,000 agents in formations on a flat field can be simulated headless at a 30 Hz tick. This is the sim half of the scale gate, and the sim the integration wave builds on.

## Scope
In: A headless sim of agents in formations on a flat field, with its bench.
Out: Rendering, networking, siege navigation and real combat balance.

## Context & constraints
mork's horde measurement was voxel navigation and says little about formations on a field, so this spike measures the real thing. deb19 has four threads, so the threading result is what decides the gate.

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
