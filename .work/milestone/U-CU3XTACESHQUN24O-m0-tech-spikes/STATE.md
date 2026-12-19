---
phase: initialize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - Every spike reports against its own success criteria, with measurements taken on the reference hosts of D-KPT4F4OSPTZG3BFM
  - A written language evaluation judges only the failures pomar causes, and lets the owner make the exit call (D-YYKSCS6TKRTJYGEJ)
  - The two 5,000-agent scale gates (D-BL4EQ7G7ZG3F3M3I) are passed, or each miss is explained as language-caused or as a design problem
  - The M0 work finishes within about four weeks of opening, with the campaign-throughput spike cut first if the time box is tight
---

# milestone/m0-tech-spikes

## Purpose
Find the project's biggest technical risks before design builds on them, and give the owner what they need to judge the provisional language. It is a set of parallel tech spikes, time-boxed to about four weeks (D-QKUEHKSELVD4AB6Y).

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
- [ ] decision: the netcode bandwidth target per client, needed before s-net can pass
- [ ] decision: the campaign size and daily-tick budget for s-campaign
- [ ] decision: the format and author of the written language evaluation
- [ ] backlog: siege navigation (walls, gates, ladders) and avatar melee latency, as a later milestone
- [ ] learning: whether pomar's threading ergonomics need a job system for the battle sim

## Log
- 2026-12-19 initialized
