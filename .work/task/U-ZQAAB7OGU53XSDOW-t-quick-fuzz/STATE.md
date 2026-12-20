---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - claude
created: 2026-12-20
success_criteria:
  - The fuzz test still feeds the host random, truncated and corrupt datagrams of every kind it hears, and passes within a small share of the 10 s timeout, timed with the host's load average stated
  - mise run check passes
---

# task/t-quick-fuzz

## Purpose
The pre-commit check passes on a loaded host: the host fuzz test (core/net/room_test.pmr test_no_bytes_make_the_host_panic) takes 6.5 s of its 10 s timeout on an idle host and fails under load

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
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
