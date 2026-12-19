---
date: 2026-12-19
read_if:
  - two builds or platforms disagree on a state hash
refs:
  - bench/net-hash/main.pmr
---

# L-ARLB2PIAHUFGAJOG Toolchain (our design): hash every 25 ticks with and without each input, then trace the arguments, to bisect a cross-platform desync

## Observation
The way two Windows runs found the divergence: hash agents and formations every 25 ticks, once with orders and steering and once without each of them, to name the first tick and the input that matters; then log the bits of the angle functions' arguments and results to name the call. The flags stay in the net hash printer; the trace steps were removed once they had found the cause.

## Why it matters
A run costs a CI round, so each one must cut the search space. Switching inputs off narrows by cause, a trace narrows by call.
