---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents render at 1920x1080 at 60 fps with p99 at least 30 fps, host server and client on one machine, measured on gpc21 under the quiet-host runner
  - The report names the LOD tiers used and their cost, including the loopback encode
---

# slice/s-battle-render

## Purpose
Measure whether 5,000 blocky rigid-part agents can be drawn with the host server running on the same machine. LOD tiers are added only as far as the budget needs.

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
