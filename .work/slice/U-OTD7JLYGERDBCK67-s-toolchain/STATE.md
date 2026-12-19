---
phase: initialize
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A fresh checkout builds and runs an empty core, server and client through mise tasks with pinned tool versions
  - The same empty skeleton builds for Windows
  - The static-analysis gate runs in the hooks and fails on a seeded defect
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-toolchain

## Purpose
Pin the pomar toolchain, set up the starting repo layout (core, server, client and content as a layout to start from and not a design), the static-analysis gate and the mise tasks that run them.

## Scope
In: Toolchain pin, layout, gate, mise tasks. Build output goes under /scratch/$USER/horse-and-sword.
Out: Any game logic, and tests (D-D4FZG3W2Q7WUFBOS).

## Context & constraints
The pillars require static analysis to gate every commit. darg-pomar's toolchain pins are the precedent to adapt.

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
- 2026-12-19 rescoped slice/s-toolchain → slice/s-toolchain (parent U-D4SGJOS7P47XSXXI → U-CU3XTACESHQUN24O)
