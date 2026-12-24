---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - An independent review has judged how the two parts are taken and put together, against D-BL4EQ7G7ZG3F3M3I's limits of 16.67 and 33.3 ms, before the runner is changed
  - One command takes the processor's part of the render gate's scenes on rob1.lan, from a client built on gpc21 and copied over, under rob1's measuring lock, and leaves nothing running there
  - The same command takes the graphics card's part on gpc21 as loaded as it is, and says for each scene whether the two parts together hold
  - It compares two builds on rob1.lan and says how much slower each part became, with the spread between runs of one build beside it
  - The decision replaces D-KPT4F4OSPTZG3BFM, whose sim gate on deb19 stays, and nothing in the repository still sends the render gate to gpc21 alone
---

# task/split-the-frame-gate

## Purpose
Judge the time of a frame on machines that can: the owner agreed on 2026-12-24 that rob1.lan measures the processor's part and compares builds, and gpc21 only the graphics card's part, since one is too slow at drawing and the other never quiet.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
First an independent look at the method: whether the parts may be added (they overlap where the driver works while the card draws), what p99 of a sum means when each part has its own, how rob1's older processor and gpc21's busy clock bear on the limits. Then the runner. Figures so far: the learning on rob1.lan and gpc21:/scratch/agent1/horse-and-sword/scratch/render-gate.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
