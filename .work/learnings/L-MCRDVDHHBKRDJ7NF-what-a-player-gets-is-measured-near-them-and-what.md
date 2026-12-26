---
date: 2026-12-26
read_if:
  - you measure what a player receives over a bad link
  - you reckon how much of a socket's send buffer something takes
refs:
  - core/net/snapshot_test.pmr#held_bytes
---

# L-MCRDVDHHBKRDJ7NF What a player gets is measured near them, and what a datagram costs in the kernel's charge

## Observation
A measure over every block of the battle said that a player came back from a cut as fast as before, while what stood near them came back a third of a second later: the far blocks are many and drown the near ones. And the kernel charges a datagram by its buffer and not by its bytes, 2304 for a full one, so some 46 of them fill half of the default send buffer.

## Why it matters
Judge what a player gets by the blocks near their soldier, apart from the rest. And reckon what a burst does to the others in the kernel's charge: counted in bytes on the wire it looks like about half of what it takes.
