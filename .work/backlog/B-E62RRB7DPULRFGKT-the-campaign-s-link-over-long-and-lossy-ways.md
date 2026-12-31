---
created: 2026-12-31
---

# B-E62RRB7DPULRFGKT The campaign's link over long and lossy ways

## Why
Measured over a simulated link in U-KP5QYBLBPWI2HXXB. It matters for play over the internet (B-665L75EVPCBA3PMO), not on a home network.

- The host waits 0.1 s before it sends a part of a patch again, whatever the way is like (`RESEND_FIRST_S` in `core/campaign_net/feed.pmr`). At a round trip of 250 ms 41 % of the parts were repeats, at 700 ms 67 %; 1.3 MB took 10 s and 18.6 s, against 6.2 s at 40 ms.
- Two samples of motion lost in a row can make the company stand for a frame, since the client plays 0.15 s behind and that covers one.
- Over open land a party is taken into a place from up to 0.65 km out within a minute, which can show as a dash at the slowest speed.

## Done-when
- The first wait follows the round trip that was measured, and at 250 ms fewer than one part in ten is a repeat
- Two lost samples do not stop a party on the map, and entering a place looks like riding in

## Notes
TODO
