---
date: 2026-12-19
read_if:
  - you parallelise sim work, need a job system, or rely on replay or lockstep
refs:
  - core/battle/runner.pmr
  - core/crew.pmr#Crew
---

# L-5WB3JRGUEWTIHQZC Fork-join over pomar std threads is enough for the battle sim and is bit-deterministic across thread counts

## Observation
Language and library: persistent workers woken by a one-slot Channel each, a WaitGroup of 64-agent pieces and an atomic word to claim them by need no job system, since steer allocates nothing; the serial grid build bounds the speed-up. At s-battle-sim's close (U-22TSEVBGCRRGGJ2E) 4 threads gave 2.6x to 3.4x on the crush's p99. In the gate of record (bench/results/gate.jsonl at 0c54d3c, deb19) the median tick still gains 3.2x (2.34 to 0.74 ms) but the p99 only 1.2x (4.11 to 3.49 ms): the slowest ticks no longer spread, and which phase holds them was not measured. Occasional 5 to 7 ms ticks were most likely OS scheduling of a futex wait; the runner now waits for pieces, not for workers to wake (our design). The same binary gives bit-equal state at 1 and 4 threads; since the sim got its own trig (core/battle/trig.pmr) it also matches Windows MSVC/UCRT, at every sim checkpoint and in the net battle's hash with orders (L-2WBD3TEPZOA4AU25, L-MGV5NNWPDZRJRH4D).

## Why it matters
A job system is only needed once sim work allocates (path queries), and then with an arena per worker made at setup. Threads buy the median tick, not the tail that the p99 gate judges, so a tighter sim budget would first need the slow ticks found.
