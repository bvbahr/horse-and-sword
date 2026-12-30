---
status: accepted
importance: structural
date: 2026-12-30
read_if:
  - you change the C compiler or its flags
  - you compare speed figures from before and after 2026-12-30
  - a build should use gcc
refs:
  - toolchain/env.sh
  - toolchain/check-copy.sh
---

# D-YQD4DYWOYACKOALJ Linux builds with clang and the flags pomar's C needs under it

## Context
pomar takes the host's `cc`, which is gcc on most of Linux. A side finding of a trial was that clang makes the battle's tick shorter. The owner asked for clang as the default on 2026-12-30.

## Decision
Linux builds with clang and the flags that pomar's C needs under it, named in one place that every task and dev script sources. A CC that the host sets wins. The tests count as a pass for main only when they ran with the default. macOS keeps its own clang and gets the two flags for pomar's C; Windows keeps Microsoft's compiler.

## Why
On gpc21 a client's median frame is 26 to 39 % shorter than with gcc and the crush's median tick 6 to 12 %, with equal digests, net hash, saves and screenshots, and a build costs less processor time. That is room for more soldiers at no change to the game.

The flags are not a matter of taste: without them clang can return a stale value, or a number that is not equal to itself, for code that pomar allows (L-444L2RPD7JH4X62J). Each costs 0 to 3 % at the median, less than the runs differ among themselves.

One default and no silent fall back to gcc, since two hosts would then play and measure different programs. A host without clang can still commit and land, which need no compiler.

lld is not asked for: clang's package brings what link-time optimisation needs through GNU ld, and with lld neither builds nor ticks were faster beyond the noise.

## Consequences
Bench records from before name no compiler and are gcc's, so a step in them on this day is the compiler. The gates on deb19 and rob1 have not run with clang yet. The flags can go when pomar passes them itself or its C no longer needs them.
