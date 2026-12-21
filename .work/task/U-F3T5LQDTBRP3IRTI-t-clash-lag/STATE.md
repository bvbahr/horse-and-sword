---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A play run's end-of-run report says, for the clash and for the whole run, the client's frame time spread, how late snapshots arrived and how often the view ran out of them, and how far the host's word moved the predicted avatar
  - The host's end-of-run report says the bytes and datagrams per snapshot to each player, p50, p99 and worst
  - The cause of the owner's lag and rubberbanding at the clash on deb19 + turd1 is named from those numbers
  - The cause is fixed, or the fix is scoped with the owner
---

# task/t-clash-lag

## Purpose
TODO: why this unit exists, in one or two sentences.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Instrument the client and host reports (Sonnet coder), then the owner reruns deb19 host + turd1 client

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
