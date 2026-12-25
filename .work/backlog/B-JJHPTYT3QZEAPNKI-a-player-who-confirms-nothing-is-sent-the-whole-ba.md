---
created: 2026-12-25
---

# B-JJHPTYT3QZEAPNKI A player who confirms nothing is sent the whole battle again every snapshot

## Why
When a player's confirmations stop for about 2.1 s, their baselines are too old and the host sends them every snapshot in full: 400 to 420 datagrams a second in place of 20, by estimate 3.8 Mbit/s against a budget of 3.0. It lasts until their seat lapses, about 1 s when nothing gets through and up to 6 s when only the way to them is dead. On a wireless network that air is shared, so a player who walks out of range can cost the others theirs; nobody has measured it. Where the host cannot resolve the player's address, those datagrams also fill the one socket's send buffer, and the others get no snapshots for about 0.9 s.

## Done-when
- A player who confirms nothing is sent no more a second than the upload budget allows, and no more datagrams than leave the others room in the send buffer
- A player whose link comes back sees the whole battle again as soon as today, within what a snapshot in full takes

## Notes
From the review of U-EHSD2YBZNCPZTYHJ; core/net/snapshot.pmr#baseline. The rig is gpc21:/scratch/agent1/horse-and-sword/scratch/bad-link-review (lan.py, bounds.txt): host and three clients on one bridge. A larger send buffer does not help: the kernel's most is its default.
