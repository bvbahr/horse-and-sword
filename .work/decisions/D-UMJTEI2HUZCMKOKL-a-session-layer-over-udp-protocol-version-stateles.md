---
status: proposed
importance: structural
date: 2026-12-20
read_if:
  - you are letting the host listen beyond the loopback, or changing how a player joins, is known or leaves
  - you add a field every datagram carries
refs:
  - core/net/serve.pmr#seat_of
  - client/served.pmr#join
  - core/net/udp.pmr
---

# D-UMJTEI2HUZCMKOKL A session layer over UDP: protocol version, stateless join challenge, session tokens and timeouts

## Context
A review of the UDP netcode on 2026-12-20 found that the host seats whoever sends it the first datagram that decodes as a command (core/net/serve.pmr, `seat_of`), and that it knows a player only by address and port. That is enough for single player over the loopback (D-Y2CTB5SOQUWWXMAL), but not for co-op over a network (D-NR5SKYI3RXMGJM2M), which the project's purpose asks for. This record is a draft for the owner: it names the problem and a direction, and stays `proposed` until the backlog item that carries it is started and the owner accepts or changes it.

## Decision
Draft: put a thin session layer between the UDP sockets and the netcode's messages, which the host and every client speak before and around the battle's traffic. Every datagram carries a protocol id and version, so a stray or old client is refused by name, not misread. A client joins through a stateless challenge: its request is at least as long as the host's answer, the answer is a cookie the host can check without keeping state, and only a client that returns the cookie gets a seat and a session token. From then on each datagram carries the token, a seat is freed after a silence the content sets or on an explicit leave, and the join is repeated until answered. Encrypting and signing the traffic, as a protocol with keys handed out by a matchmaker would, is left out for co-op between friends, and is the main question for the owner.

## Why
- A host on a public address that answers a 15-byte command with kilobytes of snapshots at 20 Hz can be used to flood a third party with a forged source address. A request at least as long as its answer, and no snapshots before the cookie returns, takes that away.
- Address and port alone let anyone who can forge or guess them take a seat or speak for a player, and a NAT that moves a client to a new port turns it into a new player and leaves a seat that is never freed.
- A protocol id and version turn a mismatched build, which today decodes as garbage or as a different message, into a refusal with a reason. That matches the pillar that saves and content fail loudly and do not fall back silently.
- A layer under the messages, not new fields in each, keeps the snapshot and command codecs as the contract D-HIF5COZLUTITDA4D made them, and lets the bench's simulated link carry the same bytes.

## Consequences
- A few bytes more per datagram (id, version, token), which comes out of the 3 Mbit/s per player budget, and a round trip more before the first snapshot.
- Single player goes through the same handshake over the loopback, which keeps the two modes from drifting apart.
- Leaving out encryption means a player on the same path can read or alter traffic. That is accepted only if the owner agrees for co-op among friends, and has to be revisited before any hosting service or matchmaking.
- The seat a client gets no longer depends on the order datagrams arrive in. Which seat a player takes moves to the join, where the roster at join (B-TOCQUX5LCQ72PTCX) also belongs.
