---
date: 2026-12-19
read_if:
  - you reconsider lockstep, or the bandwidth budget falls to about 1 Mbit/s
refs:
  - core/net/lockstep.pmr
  - content/net/net.json
---

# L-4JO4GDILLNCVHJCV Performance (our design): lockstep of orders is 31 times smaller on the wire but every client runs the whole sim, and its delay is lead plus playout

## Observation
Lockstep of orders sent 0.03 Mbit/s a player against snapshots' 0.94, and cost the host 0.005 ms a tick. Each client must run the whole sim (1.7 ms p99 a tick single-threaded for 5000 agents on deb19, growing with the battle), and an order's delay is lead plus playout, which has to cover the slowest link: about 146 ms of them at 100 ms round trip is the first setting without stalls. It also needs a full-state transfer for a joiner or a desynced client, so it carries a snapshot codec too.

## Why it matters
These are the terms on which lockstep would beat snapshots; the netcode decision weighs them. At 200 ms round trip it takes p99 291 ms, so the budget has no margin for a slower link.
