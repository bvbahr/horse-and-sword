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

A stray or old client is refused by name, not misread. The anti-flood cookie (a request at least as long as the host's answer, a cookie the host checks without state), a budget for incoming datagrams, and encryption wait for internet play (B-ZKFYLQWY6ML4LXL5, B-665L75EVPCBA3PMO).

## Why
- Address and port alone let anyone who can forge or guess them speak for a player, and a NAT that moves a client to a new port turns it into a new player and leaves a seat that is never freed.
- A protocol id and version turn a mismatched build, which today decodes as garbage or as a different message, into a refusal with a reason. That matches the pillar that saves and content fail loudly and do not fall back silently.
- A layer under the messages, not new fields in each, keeps the snapshot and command codecs as the contract D-HIF5COZLUTITDA4D made them, and lets the bench's simulated link carry the same bytes.
- Join is where the host first listens beyond the loopback, so building it on "the first datagram seats you" and adding a handshake later would design join twice.

## Consequences
- A few bytes more per datagram (header, player key), which comes out of the 3 Mbit/s per player budget.
- Join and accept add a round trip before the first snapshot, and the cookie will add a second, so a player waits that long longer to see the battle.
- Single player goes through the same join over the loopback, which keeps the two modes from drifting apart.
- A lasting player identity, handed out at join and kept in the save, because a reconnecting client comes from a new port and a restarted host has no session state. A key that lasts one session would not do.
- A content digest at join, because a version alone misses mod and content mismatches (B-SC6LYDIAIAVD5UTK).
- A frozen prefix: the protocol id, version and refusal layout never change, so a client of another version can still be told why it was refused.
- The address-change rule: on a LAN in M1, a valid player key from a new address moves the seat (reconnects, NAT rebinding), and anyone on the same link could take a seat. Whether that is acceptable beyond friends on a LAN is decided with encryption, at internet play.
- Only client-to-host datagrams need the key, since the client already checks the host's source.
- A leave message can be lost, so the timeout is the real mechanism and leave only speeds it up.
- Until the cookie lands, a host on a public address answers a join, which is a few bytes, with kilobytes of snapshots at 20 Hz, so it can be used to flood a third party with a forged source address. That is why the host stays on a LAN until internet play.
- Leaving out encryption means a player on the same path can read or alter traffic. That is accepted for co-op among friends on a LAN, and has to be revisited before internet play, any hosting service or matchmaking.
- The seat a client gets no longer depends on the order datagrams arrive in. Which seat a player takes moves to the join, where the roster at join (B-TOCQUX5LCQ72PTCX) also belongs.
