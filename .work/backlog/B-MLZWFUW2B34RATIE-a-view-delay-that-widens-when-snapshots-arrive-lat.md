---
created: 2026-12-21
---

# B-MLZWFUW2B34RATIE A view delay that widens when snapshots arrive late

## Why
On Wi-Fi the owner's client got every snapshot after the clash but up to 172 ms apart against a 50 ms cadence, so a view 66 ms behind ran out 17 times in 42 s (2026-12-21). Packing the datagrams comes first; this is for what jitter is left.

## Done-when
- the view trails further behind while snapshots arrive late, and comes back when they stop
- the order delay it adds is measured against the 250 ms budget
- the owner has judged it in a played run

## Notes
It changes the 66 ms the owner chose in D-HIF5COZLUTITDA4D, so its bounds are their call. The owner sent it to the backlog on 2026-12-21, to see first whether packing is enough. From U-F3T5LQDTBRP3IRTI.
- 2026-12-21, turd1 over Wi-Fi with packed datagrams (p50 2 a snapshot, was 34): from the clash, over 1518 snapshots, waits p99 94 and worst 99 ms (were 152 and 172 over 842), and the view ran out once for 0.02 s (was 17 times, 0.76 s). Nothing is left for this to fix in that run; one run on one network, so kept until a worse one asks for it or the owner drops it.
