---
status: accepted
date: 2026-12-26
read_if:
  - you have the host answer a datagram, or send to an address
  - you change what a player's key may do from another address
  - you change how much the host reads before a tick
refs:
  - core/net/cookie.pmr
  - core/net/serve.pmr#answer
  - core/net/serve.pmr#hear
  - core/net/seating.pmr#sit
---

# D-ZL3OJD4D4VSXN474 A host sends its battle only where someone has shown that they hear it

## Context
Anyone can write another's address on a datagram. A host that answered a join of a few bytes with its battle, or moved a player's seat to wherever their key was last spoken from, could be used to flood a third party, and one flooded itself had its memory filled and its ticks held up (D-UMJTEI2HUZCMKOKL).

## Decision
The host answers an address with a cookie until that address has said one back, and with nothing longer than what it had from it. It keeps nothing for a cookie it hands out. Only a join that brings a cookie seats a player or moves their seat; a key alone does neither. What a player says with their key from a new address is still taken in, and answered with a cookie, so that their client joins from there.

The host reads so many datagrams in one turn and no more, and that many are never fewer than the inputs it keeps of all its players.

## Why
- Only who can read what is sent to an address can say the cookie back, which is all that has to be known before the battle is sent there. To keep a list of who has asked would be one more thing for a flood to fill.
- A player whose router gives them another port goes on within one round trip more, and loses no order, since their words count meanwhile.
- A budget below what the players may have sent while the host stood still would cut the way their avatars went (D-AGRXALHK7P2ESDDY).
- The hash is one made for short messages under a secret, since the content's digest can be foretold by anyone.

## Consequences
- A join takes a round trip longer, on every link and in single player.
- Whoever can read the traffic between a player and the host can still take the seat, and a stranger with an address of their own can still take a free one, or one whose player has fallen silent, until the host's code is built (D-LJ5O5VU4TKOGTEES, B-YFIEEEHJJUOFNF53).
- Two clients that hold one key take the seat from each other several times a second, and the host sends about three times what it sends to one.
- A client that goes on with a key the host no longer knows gets no answer, and tells its player so as for any silent host.
