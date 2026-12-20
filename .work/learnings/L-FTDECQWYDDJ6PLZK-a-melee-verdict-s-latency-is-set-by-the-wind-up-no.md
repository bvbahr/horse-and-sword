---
date: 2026-12-20
read_if:
  - you judge or budget melee latency
  - you change the wind-up, interpolation or snapshot cadence
refs:
  - bench/net/melee_run.pmr
  - core/net/snapshot.pmr
---

# L-FTDECQWYDDJ6PLZK A melee verdict's latency is set by the wind-up, not the network alone

## Observation
From the input, a blow's verdict reaches the player after about the wind-up, minus the 66 ms interpolation, plus up to a tick waiting for the next snapshot (snapshots go on 2 of every 3 ticks), plus the downlink and its jitter, a frame and the host's tick: at a 200 ms wind-up, p99 209 ms on deb19 under M0's link. "Result shown" as the later of the blade and the verdict is the wind-up by construction and says nothing.

## Why it matters
Timing a budget from the input ties it to the wind-up length, which is a feel call; that is why D-FGZVB444O5T66XOK times it from the blade landing.
