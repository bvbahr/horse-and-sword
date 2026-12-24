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
In: what the client writes of each frame, the runner for the two machines, the decision about the hosts.
Out: making the game faster; the sim gate on deb19; a real window's present and vsync; input tied to ticks (B-W5P2FV6P64IVYUKL).

## Context & constraints
- rob1.lan is another project's measuring machine: one run at a time under its lock, clients copied over and never built there.
- How a frame's time comes about and what its percentiles say: L-BAT62O6AF3FYRNMB; rob1.lan's figures: L-LMYAORUVHO3EOSPP.
- The gate's runs for s-gore (U-RZFZBSQMAH5J23SH) and s-period-kit (U-DGL53JCVJO2GDPDE) wait for it.

## Next
Once s-four-aims is merged, whose fix touches the same files: the client times the wait for the card apart from submitting and writes a row a frame (time on the path, the frame, each part, that wait, the card, the blocks). Then the runner: each part along the same seconds of the scene, each second weighed alike, the larger of the two within 16.67 ms at the median and 33.3 at p99; the same commit and content on both machines, the same outcome of the battle, no late tick. The owner agreed on the two parts added together, which the review found wrong; they were told in chat on 2026-12-24 and the next sheet asks them whether the larger is the bar and whether rob1's processor is the reference. The rows serve either answer.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The independent review of the method (2026-12-24): the split holds, adding the two parts does not. A frame of this client takes as long as the slower of processor and card, as the card draws one while the processor makes the next: in five runs of the crush on gpc21 the median frame was 15.1 to 25.3 ms, the processor's parts 14.6 to 24.0, the card's 4.6 to 7.3. The printed medians and p99s cannot be put together honestly: four processor parts apart, percentiles over frames that weigh the quiet moments of a quick machine, and light selection, events and the swap in no part. gpc21's card slows with that host's load (1.2 to 4.2 ms for one scene), so its highest of five runs is taken; a run whose host started a tick late, or whose battle ended the other way, does not count. rob1's processor is the harder bar, by how much is not measured, so a miss there reads as not shown and not as broken. Checked against client/render.pmr#draw and the logs.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
