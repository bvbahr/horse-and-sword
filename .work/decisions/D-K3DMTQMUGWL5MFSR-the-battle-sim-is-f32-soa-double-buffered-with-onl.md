---
status: accepted
date: 2026-12-19
read_if:
  - you change the battle sim's data layout, phases or threading
refs:
  - core/battle/runner.pmr
  - core/battle/world.pmr
  - core/battle/sim.pmr
---

# D-K3DMTQMUGWL5MFSR The battle sim is f32 SoA, double-buffered, with only steer in parallel

## Context
The sim must meet 8 ms p99 at 5,000 agents on four threads, and replay, saves and a lockstep fallback need outcomes that do not depend on the thread count (snapshots, D-HIF5COZLUTITDA4D, do not).

## Decision
Agents are f32 structure-of-arrays with double-buffered position and velocity; march, grid build and resolve run serially, steer runs in parallel, each agent writing only its own entries. The sim reads no clock; benches time phases through a callback after each phase.

## Why
Each agent writing only its own slots makes the parallel phase race-free without locks and keeps results bit-equal at any thread count; no clock keeps the sim replayable.

## Consequences
Anything new that writes shared state goes in a serial phase or gets its own per-agent slot.
