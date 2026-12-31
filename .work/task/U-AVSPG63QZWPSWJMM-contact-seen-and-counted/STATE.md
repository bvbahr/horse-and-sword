---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - 'With contact_hits on, the player''s screen meets one who falls on the move where the host has them: the 504 staged blows of the review all end as the host rules, and the breakages the review found unseen each fail a test'
  - 'With contact_hits on, the watching view (client/observer.pmr) runs the blows by contact: its fighters are hurt, blocked and stopped as the battle rules, and its tests pass with the switch on and off'
  - With contact_hits on, bench/battle counts hits, blocks and stops by the touch, so that its figures are the battle's own; the sums are held against the dead and the health lost
  - 'With contact_hits off nothing changes: the picture of a scripted scenario, the bench''s figures and net:hash are main''s'
  - mise run check, net:hash, save:resume, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass; the frame gate stays within its limits
---

# task/contact-seen-and-counted

## Purpose
Before contact is switched on, everything that shows or counts a blow must go by the touch: the player's screen where people fall, the watching view, and the bench whose figures the owner is shown.

## Scope
In: the mend and the tests in `client/served.pmr` and `client/stops.pmr` that the slice's PLAN.md lists under "Known before Task 7"; `client/observer.pmr`; the counting in `bench/battle/{main,workload}.pmr`.
Out: turning `contact_hits` on; new signs on the screen; how soldiers pick their blows (`U-KITSXOCYJXDH3JOO`); the wire and the save.

## Context & constraints
- Second part of Task 7 of the slice's PLAN.md, split off so that it runs beside `U-KITSXOCYJXDH3JOO`.
- Branch `contact-seen-and-counted` from `client-non-guard-stops` (`727090d9`), which is sound and lands first, in `gpc21:/scratch/agent2/horse-and-sword/contact-seen-and-counted`.

## Next
With a coder.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
