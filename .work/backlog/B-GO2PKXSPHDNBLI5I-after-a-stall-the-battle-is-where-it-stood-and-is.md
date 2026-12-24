---
created: 2026-12-24
---

# B-GO2PKXSPHDNBLI5I After a stall the battle is where it stood, and is shown as it is

## Why
A player who comes back from a stall of some seconds finds the battle, but not as it stands:
- Hosting for themselves, the host stood still with them and then plays every tick it missed at 12 to 20 times the speed, with the keys held now: after 20 s the avatar walked 74 m in 1.7 s, and the fight went on without its player.
- Joined to another's host, the picture plays the old battle that waited in the socket for 1.5 to 2.2 s before it shows the present, and the player's guard and blows are judged by that old time meanwhile.

## Done-when
- After a stall of 8 and of 20 s a battle the player hosts goes on from where it stood, at its own speed
- After the same stalls a joined client shows the battle within a few ticks of the host from the first fresh snapshot
- A `listen_most_ms` so low that ordinary frames count as standing still is refused as it loads

## Notes
From the review of U-GNLDTZE3QVLD75D2 (2026-12-24).
- The first: `play` in core/net/serve.pmr makes up all it missed. A host that stood longer than a bound could move its start forward instead; its remote players have been away as long.
- The second: what waited in the socket is stamped with the time it is read, which drags the estimate of `heard` in client/view_clock.pmr back, and fresh news then only moves it on bit by bit. Taking a sample at once when it lies further ahead than `clock_snap_ms` brought the view to 2 ticks behind the host after a stall of 20 s; not tried under jitter (`bench:net`, `bench:melee`).
