---
date: 2027-01-01
read_if:
  - you read loss out of missing confirmations
  - you measure what a player's line costs or carries
refs:
  - core/net/snapshot.pmr#say_taken
---

# L-S4WC6AIEBLZPS2IM A faultless line can look lossy when its confirmations do not all go out

## Observation
A player on a faultless line, standing far from the formations, was sent thousands of blocks whole again every half minute, 89 kB a second at 60 frames and 345 kB at 20, where 51 kB do. A client then confirmed block by block, and a snapshot of far blocks owed more confirmations than one packet carried. It said the newest ones three times over and the rest never, and the host takes what it does not hear of as lost.

None of the measurements before had shown it, since their simulated line confirmed each block by itself.

## Why it matters
Whatever reads loss out of missing confirmations reads the client's own limits as loss too. A trial of a line has to go through the client's own packets, at the frame rates of weak computers as well, or it measures a player who does not exist.
