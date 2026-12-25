---
created: 2026-12-24
---

# B-F4VLCUYXVS376CLI A player whose machine slept gets back into the battle, and one who hears nothing is told so

## Why
A client that stood still, or whose link failed for a while, keeps its seat, but two things still cost the player their session or their patience:
- A machine that slept: on Linux the clock does not run meanwhile, so nothing counts as stood still, the host's news lies too far ahead, and the client ends while the host is sending to it.
- While the host is silent the soldiers stand frozen, and after 5 s the window closes, with the reason on the console only.

## Done-when
- A client that slept for a minute goes on in the battle it was in
- A player whose host is silent reads so on the screen, and why the client ended when it does

## Notes
From the reviews of U-GNLDTZE3QVLD75D2 (2026-12-24).
- A sure way for the first: when news lies beyond the reach, say the join again with the key. The same key and seat back means the same host, further on; a host begun anew hands out another key. No new field on the wire, and it would take the place of the widened reach (core/net/snapshot.pmr, `behind`).
- The message on the screen is the owner's call.
- Small things found beside it: commands and fight datagrams are held to `wire.datagram_bytes` by no code (about 700 bytes at most, so only a value set far lower would show it); the wait for the first snapshot begins again with every datagram of one; no test covers that a frame counts its silence at all, only how it is counted.
