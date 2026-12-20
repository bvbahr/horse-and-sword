---
created: 2026-12-20
---

# B-BPZWWX7J4E55OCQ3 Tell a seat move and a stale key apart from a new player

## Why
TODO: the need or problem, and who has it.

## Done-when
- the host's report counts seat moves apart from joins
- a player whose key was not recognised is told they joined as someone new
- a new client on a departed client's address starts with a reset seat

## Notes
A seat moving to a new address by key is logged like a new player and is not in the host's report. A join with a key the host no longer knows gets a fresh key and seat without the player being told. A new client that reuses a departed client's address with no key gets that seat without a reset, so its inputs restart at 1 and are ignored as repeats (rare: the OS must hand out the same port). Found in U-QTPFPC4R5OD27VSN.
