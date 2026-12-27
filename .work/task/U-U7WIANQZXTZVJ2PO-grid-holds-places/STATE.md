---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-27
success_criteria:
  - 'Battles run as before: the digests of crush and four_tiers on the shipped content match origin/main 5a32731 tick for tick on 1 and 4 threads, and mise run check passes'
  - On deb19 on 1 thread with the shipped content, the crush's steer phase at p50 is lower by more than 0.35 ms, the spread that build layout alone gives it
  - mise run bench:gate is within on every bench
---

# task/grid-holds-places

## Purpose
Half of the crush's tick is steer pushing each agent off the bodies it overlaps. That scan visits every agent of nine cells and fetches each one's place and width from three arrays scattered by agent index, so it waits on memory. The contact-hits trial sits just over the 8 ms bar (D-BL4EQ7G7ZG3F3M3I) on 1 thread, and every battle pays this cost.

## Scope
In: keep what the scans read of each agent beside its index in the grid as the grid is built, and read it there: the overlap push first, then the enemy searches where that pays.
Out: changing the grid's cell size or order, or what any scan decides; the contact code (task/contact-hits-cost).

## Context & constraints
The grid is rebuilt each tick from the tick's starting places, which do not change until resolve swaps the buffers, so a copy taken then is what the scans read now. The scans' order decides ties and float sums, so it stays. A trial of the overlap push on the contact-hits-cost branch kept the digests and took steer50 from 3.79 to 2.84 ms on deb19.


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
