---
date: 2026-12-19
read_if:
  - you change the snapshot encoder, its rate, tiers or the agent count of battles
refs:
  - core/net/snapshot.pmr
  - content/net/net.json
---

# L-APLPD2C7ZUNUSSLQ Performance (our design): snapshots of 5000 agents fit 3 Mbit/s a player only as deltas with a near and far tier

## Observation
For a 5000-agent battle and 8 players, deltas against the client's last confirmed state with near blocks every snapshot and far blocks every fourth gave 0.94 Mbit/s a player at 20 Hz (1.68 at the worst second of five seeds). The same state sent whole at 30 Hz was 2.9 at its worst second, at the edge of the 3 Mbit/s budget.

## Why it matters
The bandwidth budget holds because of the delta baseline and the tiering, not because of the rate. Growing battles or adding per-agent fields spends from this margin first.
