---
date: 2026-12-27
read_if:
  - you make contact or hit tests cheaper, or add a prefilter to them
refs:
  - .work/decisions/D-ENMXGY6ZVKDLQPSP-blows-hit-what-the-drawn-weapon-touches-under-phys.md
---

# L-SAG26UYNULBIZRSI Performance (our design): a cheaper contact bound must be proven, not shown by digests

## Observation
Three cuts to the trial's contact search kept every digest, net hash and save on the benches, yet review showed each could add or drop a hit in a corner the benches never reach: a per-battle search area, a per-pose bound by box reach, and ball tests run in the struck fighter's frame. Made exact, the cheaper tests still took the crush from 8.93 to 6.78 ms on one thread, against 6.04 for the inexact ones.

## Why it matters
Digests sample a few battles and cannot prove a bound. A bound must be proven against the test it guards. The cheap and exact pattern is to test in the cheap frame with a margin, and let the rule's own test decide inside that margin and for degenerate pieces. The margin assumes metre-scale coordinates relative to the striker, which modded geometry must keep.
