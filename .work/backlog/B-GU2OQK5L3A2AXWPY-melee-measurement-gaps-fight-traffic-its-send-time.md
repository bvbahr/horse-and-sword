---
created: 2026-12-20
---

# B-GU2OQK5L3A2AXWPY Melee measurement gaps: fight traffic, its send time, the link relay and the kill pace

## Why
TODO: the need or problem, and who has it.

## Done-when
- the host report counts and times fight traffic
- the link relay is committed and documented in mise tasks

## Notes
From s-melee-in-client (U-57PWOSZSND7VL2EG):
- The server's report counts snapshots and the outcome but not fight datagrams, so the upload figures leave melee traffic out; and `tell_fights` runs between `sim_ns` and `capturing`, so its time is in neither.
- The client-under-link run went through a scratch UDP relay applying net.json's link; commit it as a tool beside bench:net so the run can be repeated.
- bench:melee sends the bots' wind-ups as a bench-only datagram, not in the snapshots, so its numbers leave the codec out.
- The kill pace is its own task since 2026-12-24, U-E7LESYWH2R5XVY62.
