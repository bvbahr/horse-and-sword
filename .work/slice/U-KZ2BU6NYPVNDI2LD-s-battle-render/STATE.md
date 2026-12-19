---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - "5,000 agents render at 1920x1080 on gpc21 under the quiet-host runner at 60 fps with p99 at least 30 fps, along a fixed scripted camera path that puts the whole army in view at its worst"
  - "Placeholder block sizes come from content, and the report says that posing CPU counts toward the frame budget"
  - "The report names the LOD tiers used and their cost"
  - "OpenGL is the graphics API (D-QW32LQPJMJ5U6ITM)"
  - "Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design"
---

# slice/s-battle-render

## Purpose
Measure whether 5,000 blocky rigid-part agents can be drawn, against a stub server so it need not wait for the sim. LOD tiers are added only as far as the budget needs.

## Scope
In: A renderer of 5,000 rigid-part agents driven by a stub server, with LOD as needed.
Out: Final art, the real sim and the host-server load, which s-render-gate adds.

## Context & constraints
The art is rigid blocks (D-OAAYNJPTJ2CBZS4Z), so instancing is the starting point. On mork's reference machine posing 300 humanoids cost 2.4 ms of CPU and drawing them 5.6 ms of GPU, so thousands need LOD.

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
