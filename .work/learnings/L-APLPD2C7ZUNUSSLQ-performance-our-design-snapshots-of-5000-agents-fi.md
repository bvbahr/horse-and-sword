---
date: 2026-12-19
read_if:
  - you change the snapshot encoder, its rate, tiers or the agent count of battles
refs:
  - core/net/snapshot.pmr
  - content/net/net.json
---

# L-APLPD2C7ZUNUSSLQ Performance (our design): snapshots of 5000 agents fit 3 Mbit/s a player as deltas, and the near and far tier keeps the margin

## Observation
For a 5000-agent battle and 8 players, deltas against the client's last confirmed state with near blocks every snapshot and far blocks every fourth gave 0.94 Mbit/s a player at 20 Hz (1.68 at the worst second of five seeds). Without the tier, every block every snapshot, it was 1.64 mean and 2.15 at the worst second at 20 Hz, and in an earlier single-seed sweep 2.18 and 2.91 at 30 Hz, at the edge of the budget (U-Z3NABSC7DBIZKVBW). Every run sent deltas; a whole-state stream was not measured.

## Why it matters
The tier cuts the mean by about 40 % at a given rate, and it is what leaves room to raise the rate: without it 30 Hz reaches the budget's edge. Growing battles or adding per-agent fields spends from this margin first.
