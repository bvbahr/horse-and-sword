---
phase: finalize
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
Every criterion holds: finalize and close. What a miss on rob1.lan means is asked on drive-calls/2026-12-24a-rabble-guards-frame and changes D-BVLTGV3LTDOXIAG7 only.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The independent review of the method (2026-12-24): the split holds, adding the two parts does not. A frame of this client takes as long as the slower of processor and card, as the card draws one while the processor makes the next: in five runs of the crush on gpc21 the median frame was 15.1 to 25.3 ms, the processor's parts 14.6 to 24.0, the card's 4.6 to 7.3. The printed medians and p99s cannot be put together honestly: four processor parts apart, percentiles over frames that weigh the quiet moments of a quick machine, and light selection, events and the swap in no part. gpc21's card slows with that host's load (1.2 to 4.2 ms for one scene), so its highest of five runs is taken; a run whose host started a tick late, or whose battle ended the other way, does not count. rob1's processor is the harder bar, by how much is not measured, so a miss there reads as not shown and not as broken. Checked against client/render.pmr#draw and the logs.
- The two-host gate on its branch (cc5a465 to e60a4de, 2026-12-24), by its author's measure, not yet reviewed: one command builds on gpc21, measures the processor on rob1.lan under its lock and the card on gpc21, and leaves nothing there. Its first whole run took 62 minutes and judged one scene of five: render-tiered holds with 2.90 and 6.63 ms. The four battle scenes got no verdict, as gpc21's host started ticks late (load 20 to 80) and the scripted battle ends otherwise at another frame rate. The processor alone on rob1.lan, median and p99 with each second alike: crush 12.8 to 13.0 and 18.5 to 18.7 ms in three runs, follow 5.6 to 5.9 and 15.7 to 16.1 in six, every soldier in full detail 19.1 to 19.3 and 21.7 to 23.5 in five (that scene only reports). A build compared with itself on the crush differs by 0.10 ms at the median and 0.07 at p99, within its spread. The parts and the wait account for the frame to 0.02 ms. Logs: gpc21:/scratch/agent1/horse-and-sword/scratch/frame-gate.
- The independent review of the two-host gate (2026-12-24): the measuring and the putting together are right (a program that shares no code with it gives render-tiered the same 2.90 and 6.63 ms; no wait is hidden in a part; a time limit, a held lock and a stop midway leave rob1.lan clean). Four scenes got no verdict because runs are thrown away that the verdict does not depend on: all 15 pairings of the crush, late card runs and both endings included, give 12.76 to 13.14 and 18.45 to 18.72 ms, within the limits. The warm-up, counted in frames, drops the first 5 seconds of render-gate-follow on rob1.lan. The feed's time grows with the frame before it, 0.72 ms for each 50 ms, so the processor reads about 1 ms high there. Figures: gpc21:/scratch/agent1/horse-and-sword/scratch/frame-gate-review.
- Fix round, f54df03 (pushed), the author's figures, not yet reviewed: a bench that hosts its battle goes by the frame, so the three scenes with limits are judged and within them, larger of processor and card: tiered 2.92 / 5.55 ms, follow 5.98 / 13.19, crush 11.49 / 16.77 (limits 16.67 / 33.30); the crush's feed median on rob1 2.79 ms; every run of a scene ended alike on both hosts; crush against itself within the spread; net:hash and save:resume main's; smoke passes after the spectate script's asks moved to 17.5, 19.5 and 21 s. The gate took 38.5 minutes, 23 of them waiting for gpc21's card to be free. Records in bench/results/gate.jsonl; logs gpc21:/scratch/agent1/horse-and-sword/scratch/frame-gate/.
- Independent look at the fixes, f54df03 (2026-12-24): merge, nothing to mend. A player's game is untouched, by reading and by trial (a run by the clock, a host that stalls and a silent seat behave as on main). A program that shares no code with the gate gives the same three verdict figures. Of the 1.5 ms the crush lost, 1.05 are the feed's, which now takes in as many snapshots a frame as a player at 60 frames a second does; the rest is another course of the battle. check, smoke, net:hash and save:resume pass, and the spectating gate 10 of 10 at a load of 34 to 91.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
