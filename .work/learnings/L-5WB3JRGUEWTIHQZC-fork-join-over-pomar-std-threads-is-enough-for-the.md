---
date: 2026-12-19
read_if:
  - you parallelise sim work, need a job system, or rely on replay or lockstep
refs:
  - core/battle/runner.pmr
---

# L-5WB3JRGUEWTIHQZC Fork-join over pomar std threads is enough for the battle sim and is bit-deterministic across thread counts

## Observation
Language and library: persistent workers woken by a one-slot Channel each, a WaitGroup of 64-agent pieces and an atomic cursor give 2.6x to 3.4x at 4 threads on the crush with no job system, since steer allocates nothing; the serial grid build bounds the speed-up. Occasional 5 to 7 ms ticks are most likely OS scheduling of a futex wait; the runner now waits for pieces, not for workers to wake (our design). The same binary gives bit-equal state at 1 and 4 threads and on two Intel CPUs with glibc 2.41, with libm sin, cos and atan2 in the formation step; Windows and other libms are untested.

## Why it matters
A job system is only needed once sim work allocates (path queries), and then with an arena per worker made at setup. Netcode that relies on replay must first prove determinism per tick and on Windows.
