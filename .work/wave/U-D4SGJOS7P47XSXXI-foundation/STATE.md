---
phase: finalize
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - Both slices of the foundation are integrated
  - An empty skeleton of core, server and client builds for Windows as well as Linux, and every spike builds, checks and benches through the foundation
---

# wave/foundation

## Purpose
Lay what every spike stands on: the pinned toolchain, a starting layout, the static-analysis gate and the bench runner. Without it each spike would invent its own and the numbers could not be compared.

## Scope
In: Toolchain pin, layout, static-analysis gate, mise tasks and the bench runner.
Out: Any spike logic.

## Context & constraints
The spikes' numbers are only comparable if they share one toolchain and one runner. The skeleton builds for Windows here so that a Windows problem shows up in week one and not at the end.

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
- 2026-12-19 phase initialize → finalize
