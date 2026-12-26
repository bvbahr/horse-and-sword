---
created: 2026-12-20
priority: '2'
---

# B-665L75EVPCBA3PMO Play over the internet with a Windows client, after M1's LAN playtest

## Why
The owner wants play over the internet with a Windows client after M1's LAN playtest (sheet drive-calls/2026-12-20c): "first the LAN, and then the Internet + Windows; port-forwarding isn't a problem". It needs a Windows client, a link worse than M0's gated one (at a 200 ms round trip orders already miss their budget, D-HIF5COZLUTITDA4D), and a real GPU driver M0 did not prove.

## Done-when
- a Windows client joins a Linux host over the internet and plays a battle
- the real-GPU-driver risk on Windows is checked by play
- orders and melee are judged against what a worse link allows

## Notes
Related to B-G44T4S34LIATDSAX (a Windows cross-build from Linux), which would ease making the Windows client. NAT work is the owner's to do by port forwarding.
- Needs B-YFIEEEHJJUOFNF53 before a host listens on a public address: until then a stranger can take every seat. Nobody can have the host flood a third party any more (D-ZL3OJD4D4VSXN474).
- A Windows host does not save as its console is closed or on Ctrl+Break, only on Ctrl+C and at its regular times (from s-battle-save): it should save then too.
- The Windows half of core/net/c/udp.c sorts errors and drops cut datagrams since U-RIPCNWCRPJXF2LLM, compiled but never run. net:udp covers one good send and receive: before a playtest on Windows it should also show that a send to 255.255.255.255 is told apart from a dead socket and that a datagram too long is dropped. A stale refusal there ends the receive pass early, a millisecond's delay each.
- Encryption is its own item, for the owner: B-BPFNBZF53ICSICUA. A zip to unpack and run comes with U-RIJTR3U3S4TTBSZX for Linux and B-JC2NYBOWIDDRQ5PO for Windows.
- How friends start and join is asked on drive-calls/2026-12-26h-with-friends (how-to-join).
