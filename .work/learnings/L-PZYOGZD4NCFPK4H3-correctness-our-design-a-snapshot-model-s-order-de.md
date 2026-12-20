---
date: 2026-12-19
read_if:
  - you measure or tune how soon an order shows on screen
  - you change the snapshot rate, tiers or interpolation
refs:
  - bench/net/snapshot_run.pmr
---

# L-PZYOGZD4NCFPK4H3 Correctness (our design): a snapshot model's order delay is the sum of its stages, so measure an order by the ordered formation's own agents

## Observation
An order shows after: the way up, the wait for the host's tick, the wait for the next snapshot (longer for a formation in the far tier), the way down and the interpolation delay. At 20 Hz with 100 ms interpolation the sum had a p99 of 267 ms. The earlier measure, which counted an order as shown at its first acknowledgement over 36 orders on one seed, gave 242 ms; waiting for a snapshot holding the ordered formation's own agents, over 108 orders on five seeds, gave the 267. Both changes came in together, so the 25 ms is not the measure's alone.

## Why it matters
Measure what the player sees, not what the protocol acknowledges. Interpolation is the stage to cut, at no bandwidth cost, at the price of room to ride out a late or lost snapshot.
