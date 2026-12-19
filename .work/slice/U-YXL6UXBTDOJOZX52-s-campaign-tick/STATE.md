---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A CEL evaluator and a typed effects vocabulary run in pomar and reject bad content at load
  - Rules are evaluated at campaign volume, with the throughput reported against a stated target
---

# slice/s-campaign-tick

## Purpose
Show that the effects and events vocabulary and a restricted CEL evaluator can be built in pomar and run at campaign volume, since pomar has no CEL today.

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
- 2026-12-19 rescoped slice/s-rules → slice/s-campaign-tick
