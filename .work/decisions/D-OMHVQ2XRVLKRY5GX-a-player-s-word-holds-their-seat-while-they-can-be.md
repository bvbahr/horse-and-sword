---
status: accepted
date: 2027-01-01
read_if:
  - you change when a seat goes to the AI or comes back
  - you change what a client that gives up tells the host, or what a join said again counts for
refs:
  - core/net/seating.pmr#hear
  - core/net/seating.pmr#reach
  - core/net/serve.pmr#answer
  - core/net/snapshot.pmr#has_confirmed
supersedes:
  - D-SXE6KA5N5FPAX3WO
---

# D-OMHVQ2XRVLKRY5GX A player's word holds their seat while they can be reached, and until the battle reaches them their join is that word

## Context
A player whom the host hears but cannot send to kept the seat while their client talked, and their soldiers stood without orders that made sense. A player's address may also change under them, and anyone can write another's address on a datagram.

A join said again counted for nothing at first. But whoever waits for the first of the battle has nothing else to say: the host took their soldier every three to four seconds and gave it back at their next join, for as long as they waited.

## Decision
A player's word holds their seat only while the host's datagrams go out to them. Once none has gone out for as long as a seat may be silent, the seat is the AI's, and it is the player's again only by a join that shows they hear the host (D-ZL3OJD4D4VSXN474). A word from another address than the one they sit at never holds the seat.

A join is an ask for a seat and no word of its player, but for one case: from where they sit, with a cookie that is still good, and while they have confirmed nothing of the battle.

A client that ends because it hears nothing keeps the key of its seat, so that whoever starts it again sits where they sat.

## Why
Who hears nothing cannot play, and to be heard alone says nothing of that. The AI is a better master for the soldiers than one who sees no battle, as long as the way back costs nothing.

A good cookie was sent to the player a moment ago, so their join shows that they hear the host, which is all that a word has to show. Once they have confirmed some of the battle, their confirmations show it better, and a join that counted then would hold the seat of one who no longer hears it.

## Consequences
The host needs to know whether a send was taken, so a send that fails is a fact to tell the seating and no error that ends the host. What the system takes and loses on the way it cannot see; there the player's own silence decides.

A send the host's system has no room for says nothing of the player it was for, and does not count against their seat: it would hit all players at once, and take every seat for a fault of the host's own. The price is a player who still speaks while everything for them lacks room: they keep the seat, and their soldiers, without seeing the battle.

Who hears the host and never gets the whole of the battle keeps the seat for as long as they wait. Their client tells them so, and they or their friends decide.

Who falls silent while they wait loses the seat later than another: the cookie's life is added to the silence.
