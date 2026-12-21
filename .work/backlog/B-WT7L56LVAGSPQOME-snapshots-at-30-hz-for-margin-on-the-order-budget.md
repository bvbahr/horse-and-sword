---
created: 2026-12-21
needs: owner
---

# B-WT7L56LVAGSPQOME Snapshots at 30 Hz for margin on the order budget

## Why
Orders take 246 ms at p99 on the simulated link, against a budget of 250. At 30 Hz they took 222 over 40 seeds, for about 0.74 Mbit/s mean and 1.59 in the worst second (budget 3), which is what 20 Hz cost before the datagrams were packed.

## Done-when
- the owner has chosen the rate
- the host encode time and datagrams it adds are measured on the reference host

## Notes
It reopens D-HIF5COZLUTITDA4D, so it is the owner's call. Weigh it with B-MLZWFUW2B34RATIE, which spends the same margin. From U-YVMVIS7AAPZB6MBU.
- held: the snapshot rate is the owner's call
