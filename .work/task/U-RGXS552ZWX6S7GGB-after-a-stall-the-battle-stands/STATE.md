---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - After a stall of 8 and of 20 s a battle the player hosts goes on from where it stood, at its own speed
  - After the same stalls a joined client shows the battle within a few ticks of the host from the first fresh snapshot
  - A host that stood still takes no seat from its players for the time it stood itself
  - A `listen_most_ms` so low that ordinary frames count as standing still is refused as it loads
  - The pace of an undisturbed battle, and the view under jitter and loss, are as they were
---

# task/after-a-stall-the-battle-stands

## Purpose
A player whose machine stood still for some seconds is back in their battle since U-GNLDTZE3QVLD75D2, but finds it rushing on without them, or sees an old one. They should find it as it stands. Wanted before the owner's playtest on the LAN (step 7 of the milestone).

## Scope
In:
- how a host that stood still goes on (core/net/serve.pmr), for a player who hosts for themselves and for one who joined a host that stood;
- the moment a client shows after its own stall, and after its host's (client/view_clock.pmr);
- the least `listen_most_ms`.

Out:
- a machine that slept, the key given up by a client that ends, and any message on the screen (B-F4VLCUYXVS376CLI);
- a host too slow for its battle at all times.

## Context & constraints
- A host held for a tick or a few, by a save or a busy machine, makes them up, and must go on doing so: the clients' clocks are set by it.
- What the player sees never goes backwards (client/view_clock.pmr).
- What waited in the socket through a stall is stamped as it is read, so it says a time of the host that is long past.
- The branches spectate-gate-races and fluid-formations, which wait for the owner, change client/main.pmr and client/served.pmr; keep the change small there.

### Origin
Promoted from backlog: B-GO2PKXSPHDNBLI5I After a stall the battle is where it stood, and is shown as it is

### Why
A player who comes back from a stall of some seconds finds the battle, but not as it stands:
- Hosting for themselves, the host stood still with them and then plays every tick it missed at 12 to 20 times the speed, with the keys held now: after 20 s the avatar walked 74 m in 1.7 s, and the fight went on without its player.
- Joined to another's host, the picture plays the old battle that waited in the socket for 1.5 to 2.2 s before it shows the present, and the player's guard and blows are judged by that old time meanwhile.

### Notes
From the review of U-GNLDTZE3QVLD75D2 (2026-12-24).
- The first: `play` in core/net/serve.pmr makes up all it missed. A host that stood longer than a bound could move its start forward instead; its remote players have been away as long.
- The second: what waited in the socket is stamped with the time it is read, which drags the estimate of `heard` in client/view_clock.pmr back, and fresh news then only moves it on bit by bit. Taking a sample at once when it lies further ahead than `clock_snap_ms` brought the view to 2 ticks behind the host after a stall of 20 s; not tried under jitter (`bench:net`, `bench:melee`).

## Next
A coder works on the branch after-a-stall; an independent review follows.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Stalls, real processes stopped with SIGSTOP, view within 6 ticks of the host after going on: hosted 8 and 20 s in 278 and 305 ms, 240 and 600 ticks not played, 30 ticks a second, no jump of the avatar (before: 1.65 and 2.5 s at 150 to 430 ticks a second); joined with the client stopped 8 and 20 s in 31 and 19 ms (before: 5.3 and 2.35 s); joined with the host stopped 4 s in 347 ms (before: 1.65 s). The view never went backwards.
- Seats: a present player keeps the seat through the host's stall; one gone 1 s before a stop of 4 s loses it 2 s after the host goes on (review). The call itself has no test.
- Refused as net.json loads: listen_most_ms below 250, make_up_most_ms below 250 or from 3000 up.
- Undisturbed: old and new clock give the same view on net.json's link and at 3 and 5 times its jitter and loss; hitches of 150 and 200 ms are made up; net:hash as before at ticks 900, 1800 and 3600. At ten times and more the view's time stands 1.6 to 7.9 % where the old one ran on past standing soldiers.
- Two reviews: the first found two medium faults, both mended with tests that fail without the mends; the second, of the mends, says merge. check, net:hash, save:resume and smoke pass on 20955fe, whose tree the merge has.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
