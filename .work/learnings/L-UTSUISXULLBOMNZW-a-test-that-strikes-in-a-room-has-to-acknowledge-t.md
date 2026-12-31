---
date: 2026-12-31
read_if:
  - you write a test in which a player strikes in a room
  - a blow in a test meets nobody, or a test of a room runs into its time limit
refs:
  - core/net/room_test.pmr#let_go
  - core/net/room_test.pmr#Practice.make
---

# L-UTSUISXULLBOMNZW A test that strikes in a room has to acknowledge the host's ticks, and to fell whom it does not need

## Observation
A test client that sends only its input confirms no tick, so the host holds it for out of reach, and its blows are ruled on without word of them ever reaching it. A test in which a player strikes has to send `uplink::Ack` along with the input. In the shipped battles such a test costs seconds a blow on a loaded host, near the 60 s that a test may take: fell those it does not need before it starts, and set `room.start` to who is left, since the health set by hand does not change `formation.alive` and a side that seems to have lost most of its own is beaten.

## Why it matters
Neither shows as what it is. The first looks like a blow that missed, the second like a player who takes no soldier over, or like a test that hangs.
