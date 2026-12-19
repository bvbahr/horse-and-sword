---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - In a named debug build mode, on a named host, the 5,000-agent battle state is snapshotted, the program rebuilt and the state restored in under 1 s, with release builds excluded
  - The save is a binary format that carries a version, and a save with a mismatched version fails at load with a reason
  - Content hot reloads without a restart
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-loop

## Purpose
Prove a state-preserving restart, which gives most of the benefit of code hot reload at low risk and also proves the save format.

## Scope
In: Snapshot and restore of the battle sim, a versioned binary save and content reload.
Out: Code hot reload by dlopen, and save migration.

## Context & constraints
A release build takes 1.3 to 2.4 s in pomar, so the one-second bar applies to debug builds. std/json costs about 84 bytes of arena per byte, so the save is binary. Saves and content must move forward (see PILLARS.md).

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
- 2026-12-19 rescoped slice/s-loop → slice/s-loop (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
