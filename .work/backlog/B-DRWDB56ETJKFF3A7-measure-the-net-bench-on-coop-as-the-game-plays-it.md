---
created: 2026-12-20
---

# B-DRWDB56ETJKFF3A7 Measure the net bench on coop as the game plays it: take-overs, order margin and avatar error

## Why
TODO: the need or problem, and who has it.

## Done-when
- bench:net on coop follows take-overs, and order p99 and avatar error are judged against M1's criteria with melee in the tick

## Notes
From s-own-troops (U-3ZFYSTONISS7QVXW), for M1 slice 9's gates:
- The net bench's pilot does not follow its avatar into a new body; its avatars never fall in 40 s, and a take-over would leave the pilot steering a corpse.
- Order p99 on coop is 244 ms against 250 on deb19 (4 of 540 over; M0's field had 233), as more formations stand far from the avatar. The bench client sends in the cue's instant; the real client now gives an order in the frame it is read, so it adds no frame, but nothing measures the real client.
- The avatar's "error stood on screen" p99 is 2.7-3.6 s on coop: within the snap gate, but worth a look with directional melee (slice 4).
