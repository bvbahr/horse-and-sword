---
phase: initialize
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - "The sim's state hash after N ticks on Windows matches Linux, as a one-off run recorded in Evidence"
  - "The client draws a frame on Windows and someone looks at it; on the deb19 VM, which has only OpenGL 1.1, this needs Mesa's software renderer (llvmpipe's opengl32.dll beside the client), the sim is checked headless, and rendering on real Windows drivers is out of scope"
  - "The Windows host is the one the owner names in D-… (pending)"
  - "Any failure is attributed to the language, a library or our design"
  - "Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design"
---

# slice/s-windows

## Purpose
Prove the same build runs on Windows, since pomar's Windows support is unproven in practice.

## Scope
In: Running the skeleton's successors (sim and client) on Windows.
Out: A Windows installer, packaging and macOS.

## Context & constraints
No named host runs Windows yet. The skeleton already builds for Windows in s-toolchain, so this slice's risk is runtime behaviour.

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
- [ ] decision: the owner names the Windows host (pending)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-windows → slice/s-windows (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
