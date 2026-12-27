---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-27
success_criteria:
  - With the rule of contact-hits-trial add97d2, the crush's tick on deb19 on 1 thread is at most 8 ms at p99, median of five (D-BL4EQ7G7ZG3F3M3I), by bench:gate
  - The digests of the crush and the four tiers match add97d2's tick for tick on the same seeds, so only the cost changes; hash alike on 1 and 4 threads, and a saved battle resumes alike
  - Where the contact code's time goes is measured before and after each change
---

# task/contact-hits-cost

## Purpose
The owner wants contact hits to be affordable before deciding on them (2026-12-27, in the session: "we need to fix the perf issues first"). The trial needs two threads on the host, and the arrows the owner asked for come on top.

## Scope
In: making the trial's contact code cheaper without changing a verdict, on a branch `contact-hits-cost` from contact-hits-trial add97d2. Like the trial's code it is thrown away, and what it finds goes into the design's steps.
Out: changing the rule, tuning, weapon lengths, and the host on two threads.

## Context & constraints
- The trial (U-3DRT6G3WLK3R2ORR, DESIGN.md) measured 8.93 ms on 1 thread against 5.04 without it, on deb19. About 200 blow-ticks a tick cost about 10 us each (gpc21:/scratch/agent1/horse-and-sword/scratch/contact-hits/per-blow.txt), which is a lot for a few capsule tests.
- Weapon lengths adds about 0.7 ms (estimate) and arrows more, so headroom under 8 is worth reporting, but 8 is the bound.


## Next
A coder profiles the trial on the crush and cuts the cost; the lead reviews and records the evidence.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
