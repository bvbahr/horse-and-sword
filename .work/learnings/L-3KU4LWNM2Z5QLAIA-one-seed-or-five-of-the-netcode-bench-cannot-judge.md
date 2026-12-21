---
date: 2026-12-21
read_if:
  - you compare order delay between builds or read bench:net's verdict
refs:
  - core/net/link.pmr
  - bench/net/snapshot_run.pmr
---

# L-3KU4LWNM2Z5QLAIA One seed, or five, of the netcode bench cannot judge the order budget

## Observation
Order delay at p99 over single seeds of bench:net spread from 223 to 266 ms, and over groups of five from 241 to 251, around a budget of 250. Forty seeds, 4,320 orders, gave 246 give or take 3. The simulated link also draws jitter and loss for each datagram apart, which favours a design that sends many: the earliest one shows the order.

## Why it matters
The default seed can say OVER or within of the same netcode. Compare two builds over about 40 seeds, and do not read a few milliseconds of the mean as the network getting worse.
