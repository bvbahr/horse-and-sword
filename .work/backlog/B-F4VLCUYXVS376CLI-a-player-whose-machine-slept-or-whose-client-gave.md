---
created: 2026-12-24
---

# B-F4VLCUYXVS376CLI A player whose machine slept, or whose client gave up, gets back into the battle

## Why
A client that stood still goes on in its battle, but three ways of being away still cost the player their session, or could:
- A machine that slept: on Linux the clock does not run meanwhile, so nothing counts as stood still, the host's news lies too far ahead, and the client ends while the host is sending to it.
- A client that ends because the host was silent says that it leaves, which gives up the key of its seat, so starting it again does not bring the seat back.
- The player sees a frozen picture and then the program's end, with no word on the screen.

## Done-when
- A client that slept for a minute goes on in the battle it was in
- A client that ended on the host's silence gets its seat back when it is started again

## Notes
From the reviews of U-GNLDTZE3QVLD75D2 (2026-12-24).
- A sure way for the first: when news lies beyond the reach, say the join again with the key. The same key and seat back means the same host, further on; a host begun anew hands out another key. No new field on the wire, and it would take the place of the widened reach (core/net/snapshot.pmr, `behind`).
- The message on the screen is the owner's call.
- client/served.pmr is changed by two branches that wait for the owner; start after they are settled.
- Small things found beside it: commands and fight datagrams are held to `wire.datagram_bytes` by no code (about 700 bytes at most, so only a value set far lower would show it); the wait for the first snapshot begins again with every datagram of one; a host that stood still itself says that its players were silent; no test covers that a frame counts its silence at all, only how it is counted.
