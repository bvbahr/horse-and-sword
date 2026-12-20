---
date: 2026-12-20
read_if:
  - you change how the snapshot host paces far blocks, or a net bench's players
refs:
  - core/net/snapshot.pmr
---

# L-KG56OUPDLLP5ZGE4 Correctness (our design): one host-wide snapshot count starved some players of far blocks

## Observation
Far blocks were paced by one host-wide snapshot count, so with a number of players sharing a factor with `far_every`, each player saw only some of the block residues and no client ever held a whole first snapshot. bench:net missed it because its 7 remote players do not divide the pace of 4, and it checked only that what arrived decoded, not that everything arrived.

## Why it matters
A pacing count belongs to each receiver; a bench that varies the player count, and checks arrival as well as decoding, catches such aliasing.
