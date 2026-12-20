---
created: 2026-12-20
---

# B-ZKFYLQWY6ML4LXL5 A session layer for the UDP netcode: join handshake, protocol version, timeouts

## Why
The host seats whoever sends the first command that decodes, knows a player only by address and port, never frees a seat, and answers a tiny datagram with a stream of snapshots. That works over the loopback and nowhere else: it is the step between single player and co-op over a network. The direction is drafted in D-UMJTEI2HUZCMKOKL (proposed), from the UDP review of 2026-12-20.

## Done-when
- D-UMJTEI2HUZCMKOKL is accepted, or replaced, on the owner's word, including whether traffic is encrypted
- A datagram with the wrong protocol id or version is refused and counted, and the client is told why
- A client is seated only after returning the host's cookie, and the join request is at least as long as the host's answer
- A seat is freed after a silence set in net.json, or on an explicit leave, and a client repeats its join until it is answered
- The host never stops serving the others because one player's sends fail
- The bench's simulated link and the loopback client both go through the handshake

## Notes
Not planned into M1, on the owner's word (2026-12-20): a candidate for whenever the host first listens beyond the loopback.
The review's other session-level findings belong here too: `hear` in core/net/serve.pmr drains datagrams with no limit, so a flood can starve the tick, and the host trusts the tick a client acks (clamp it to the current tick).
Overlaps B-TOCQUX5LCQ72PTCX (send the roster at join) and B-7JEEE67RCQB3NN44 (the headless server).
