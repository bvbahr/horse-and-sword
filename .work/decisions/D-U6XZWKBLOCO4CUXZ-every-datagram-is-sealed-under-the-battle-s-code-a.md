---
status: accepted
date: 2026-12-31
read_if:
  - you change what a datagram must prove, or what a host answers
  - you add a datagram, or change what one carries
refs:
  - core/net/seal.pmr
  - core/net/cookie.pmr#spend
  - core/net/seating.pmr#offer
---

# D-U6XZWKBLOCO4CUXZ Every datagram is sealed under the battle's code and the two runs, and a host answers only joins

## Context
The owner chose a code and no encryption for play over the internet (D-LJ5O5VU4TKOGTEES). Left open was what a datagram has to prove, so that somebody who reads, repeats and alters the traffic, tonight's or last month's, gets no seat, gives no order and ends nobody's game.

## Decision
Every datagram but three refusals ends in a counter and a tag, made with the battle's code over its bytes, its direction, this run of the host and this run of the client. A host without a code uses zero and the same format.

The host answers a join and a datagram of another version, and nothing else. What comes under a player's key from another address is dropped, and the player joins again from there. A cookie seats somebody once. The three refusals nobody can sign are hints: they change what a player reads while their host is silent, and end nothing.

## Why
- Codes and players' keys outlive an evening, so without the two runs an old recording would pass for new.
- A host that answered commands with a cookie, as it did, could be made to send a player's battle to whoever passed the command on.
- One format for home and internet is one path to test, and its cost is small: at the full budget of eight players less than 1 % of a core on the host the pillars mean.
- Whoever forges an unsigned refusal could otherwise end a game with eight bytes.

## Consequences
- A player whose router gives them another port is without news for about half a second.
- Who has the code is trusted: it says "was asked", not who. With a key read off the wire they can take that player's seat.
- Whoever can hold traffic back can cut a player off. No signature helps against that.
- That a host is there, and what is said, stays readable.
- Each datagram is 16 bytes longer, and everything that reckons how full one is has to count them.
