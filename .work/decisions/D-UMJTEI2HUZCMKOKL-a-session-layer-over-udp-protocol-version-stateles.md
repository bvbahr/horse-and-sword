---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are letting the host listen beyond the loopback, or changing how a player joins, is known or leaves
  - you add a field every datagram carries
refs:
  - core/net/seating.pmr#join
  - core/net/handshake.pmr
  - client/served.pmr#join
  - core/net/udp.pmr
---

# D-UMJTEI2HUZCMKOKL A session layer over UDP: protocol version, content digest, lasting player key and timeouts

## Context
A review of the UDP netcode on 2026-12-20 found that the host seats whoever sends it the first datagram that decodes as a command (core/net/serve.pmr, `seat_of`), and that it knows a player only by address and port. That is enough for single player over the loopback (D-Y2CTB5SOQUWWXMAL), but not for co-op over a network (D-NR5SKYI3RXMGJM2M), which the project's purpose asks for. The owner accepted this on 2026-12-20 (drive-calls/2026-12-20d, session-scope: per-slice), with the anti-flood cookie deferred to internet play.

## Decision
Put a thin session layer between the UDP sockets and the netcode's messages, and build it in the M1 slices that use each part, not as one piece up front:
- s-join (slice 5): a fixed prefix on every datagram (protocol id, version), a join that carries the content digest, an accept carrying the seat and roster, and a lasting player key handed out at join;
- s-ai-side (slice 7): the silence timeout that frees a seat, and leave;
- s-battle-save (slice 8): keeps the player key in the save, so a resumed battle re-seats players by it.

A stray or old client is refused by name, not misread. The anti-flood cookie and a budget for incoming datagrams waited for internet play and came with D-ZL3OJD4D4VSXN474; there the traffic is signed and not encrypted (D-LJ5O5VU4TKOGTEES).

## Why
- Address and port alone let anyone who can forge or guess them speak for a player, and a NAT that moves a client to a new port turns it into a new player and leaves a seat that is never freed.
- A protocol id and version turn a mismatched build, which today decodes as garbage or as a different message, into a refusal with a reason. That matches the pillar that saves and content fail loudly and do not fall back silently.
- A layer under the messages, not new fields in each, keeps the snapshot and command codecs as the contract D-HIF5COZLUTITDA4D made them, and lets the bench's simulated link carry the same bytes.
- Join is where the host first listens beyond the loopback, so building it on "the first datagram seats you" and adding a handshake later would design join twice.

## Consequences
- A few bytes more per datagram (header, player key), which comes out of the 3 Mbit/s per player budget.
- Join and accept add a round trip before the first snapshot, and the cookie a second, so a player waits that long longer to see the battle.
- Single player goes through the same join over the loopback, which keeps the two modes from drifting apart.
- A lasting player identity, handed out at join and kept in the save, because a reconnecting client comes from a new port and a restarted host has no session state. A key that lasts one session would not do.
- A content digest at join, because a version alone misses mod and content mismatches (B-SC6LYDIAIAVD5UTK).
- A frozen prefix: the protocol id, version and refusal layout never change, so a client of another version can still be told why it was refused.
- The address-change rule: a join with a valid player key moves the seat to the address it came from (reconnects, NAT rebinding), once that address has shown that it hears the host (D-ZL3OJD4D4VSXN474). Whoever can read the traffic can so take a seat. Beyond a LAN the host's code stops that (D-LJ5O5VU4TKOGTEES).
- Only client-to-host datagrams carry the key. That a word is the host's shows by its seal, since a source address can be forged (D-U6XZWKBLOCO4CUXZ).
- A leave message can be lost, so the timeout is the real mechanism and leave only speeds it up.
- Leaving out encryption means a player on the same path can read or alter traffic. That is accepted for co-op among friends on a LAN. Over the internet they may still read it, but no longer alter it (D-LJ5O5VU4TKOGTEES); any hosting service or matchmaking has to look at it again.
- The seat a client gets no longer depends on the order datagrams arrive in. Which seat a player takes moves to the join, where the roster at join (B-TOCQUX5LCQ72PTCX) also belongs.
