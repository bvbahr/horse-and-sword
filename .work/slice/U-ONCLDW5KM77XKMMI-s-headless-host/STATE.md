---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - One host tick function serves the battle; the client hosting and the server binary both call it, with no second copy
  - The server binary hosts a battle headless from a scenario (mise run run:server), and a client joins it on loopback
  - Seats are read in one place, not in both client/scenario.pmr and core/net/content.pmr (B-K7B54ASS7H4JDQNL)
---

# slice/s-headless-host

## Purpose
One host tick function shared by the client's host and a headless server, so a dedicated host is the same code as the single-player one

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-7JEEE67RCQB3NN44 Run core/net/serve headless in the server binary

### Why
So a dedicated host is the same code as the single-player one.

### Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

### Notes
TODO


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
- 2026-12-20 absorbs B-K7B54ASS7H4JDQNL (read a seat in one place)
