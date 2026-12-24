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
- Needs B-ZKFYLQWY6ML4LXL5 (the anti-flood cookie) before a host listens on a public address: until then a forwarded port lets the host be used to flood third parties (D-UMJTEI2HUZCMKOKL).
- A Windows host does not save as its console is closed or on Ctrl+Break, only on Ctrl+C and at its regular times (from s-battle-save): it should save then too.
