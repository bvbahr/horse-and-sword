---
status: accepted
date: 2026-12-25
read_if:
  - you change when a seat goes to the AI or comes back
  - you change what a client that gives up tells the host
refs:
  - core/net/seating.pmr#hear
  - core/net/seating.pmr#reach
---

# D-SXE6KA5N5FPAX3WO A player's word holds their seat only while the host's datagrams go out to them

## Context
A player whom the host hears but cannot send to kept the seat while their client talked, and their soldiers stood without orders that made sense. A player's address may also change under them, and anyone can write another's address on a datagram.

## Decision
A player's word holds their seat only while the host's datagrams go out to them. Once none has gone out for as long as a seat may be silent, the seat is the AI's, and it is the player's again only by a join that shows they hear the host (D-ZL3OJD4D4VSXN474). A word from another address than the one they sit at never holds the seat. A join is an ask for a seat and never a player's word.

A client that ends because it hears nothing keeps the key of its seat, so that whoever starts it again sits where they sat.

## Why
Who hears nothing cannot play, and to be heard alone says nothing of that. The AI is a better master for the soldiers than one who sees no battle, as long as the way back costs nothing.

## Consequences
The host needs to know whether a send was taken, so a send that fails is a fact to tell the seating and no error that ends the host. What the system takes and loses on the way it cannot see; there the player's own silence decides.

A send the host's system has no room for says nothing of the player it was for, and does not count against their seat: it would hit all players at once, and take every seat for a fault of the host's own. The price is a player who still speaks while everything for them lacks room: they keep the seat, and their soldiers, without seeing the battle.
