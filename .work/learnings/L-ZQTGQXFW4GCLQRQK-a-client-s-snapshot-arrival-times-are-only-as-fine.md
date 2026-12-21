---
date: 2026-12-21
read_if:
  - you read or change the client's snapshot wait and starvation figures
refs:
  - client/felt.pmr
---

# L-ZQTGQXFW4GCLQRQK A client's snapshot arrival times are only as fine as its frames

## Observation
The client reads its socket once a frame, so the time between two snapshots is only known to a frame. Only waits of over two frames can be told apart from polling. A 21 ms frame makes a snapshot on time look up to that much late.

## Why it matters
Arrival figures from a slow client say more about its frames than its network. Read them beside the frame time.
