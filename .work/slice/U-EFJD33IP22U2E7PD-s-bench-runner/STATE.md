---
phase: initialize
parent: U-D4SGJOS7P47XSXXI
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A bench reports p50 and p99 from repeated runs on each host
  - A run on a loaded host waits for low CPU load up to a timeout, and a noisy run is voided and reported as such
  - The sim mode runs as agent1@deb19.lan over ssh
---

# slice/s-bench-runner

## Purpose
Build the runner that takes the gate measurements of D-KPT4F4OSPTZG3BFM: the sim over ssh on deb19, and the render on gpc21 under a quiet-host runner. Benches run periodically, not on each merge.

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
