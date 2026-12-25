---
created: 2026-12-25
---

# B-BBNVML7RSJFGWQGR Leftovers of a bad link: a host's name at the join, datagrams without room, receives on Windows

## Why
Leftovers of the bad link (U-EHSD2YBZNCPZTYHJ, 2026-12-25), none of which costs a player on a home network their seat.

## Done-when
- `--join` with a host's name waits for the network as it does with an address: today the name's lookup fails at once
- A datagram the system has no room for is counted, and told once: core/net/c/udp.c takes it as sent
- On Windows a receive that fails for another reason than would-block, no buffers, an interrupt or a reset does not end the host for all its players

## Notes
- The client's end on silence does not say why its sends failed.
