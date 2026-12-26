---
created: 2026-12-20
---

# B-223HJGXWLXZ5JV56 Net leftovers: the bench's header share and a smoke path for outcome, silence and fights

## Why
- bench:net's header count leaves out the 1-byte handshake prefix (handshake::PREFIX_BYTES) every served datagram carries, so its header share runs a byte per datagram under the server's.
- smoke covers join, play, a signal stop and resume, but not a decided battle's outcome datagram, a silent seat handed to the AI, or fight datagrams over real sockets.

## Done-when
- the bench counts the bytes the server sends per datagram
- smoke, or the playtest rehearsal, exercises the outcome datagram, a silent seat and fights over sockets

## Notes
From t-net-header-and-host-tick (U-WA45WVP722FAGNN5).
- bench:net's scenario eight says itself that orders are over their 250 ms (p99 251, 250 on main, 2026-12-25) and exits 0: decide whether a missed budget fails the run. B-BYHBOGALTTMFFNSV wants the outcome told again at a join tested.
