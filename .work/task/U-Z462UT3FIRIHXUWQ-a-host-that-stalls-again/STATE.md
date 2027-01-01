---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - Another player's avatar that goes over to where a stalled host set it on is never drawn faster than twice its top speed, also when the host stalls again on the way and when datagrams are lost
  - One who falls while going over does not slide on as a corpse
  - 'A player who is gone keeps their seat for as long as the host was awake: the time the host stood still does not count'
  - Each has a test that fails without the change, and so does what client/served.pmr does with an avatar set on
  - Every other line of the notes below is mended, or dropped here with the reason
---

# task/a-host-that-stalls-again

## Purpose
Friends who play over the internet meet a host that stalls more than once in a row. What they then see of each other should stay believable, and nobody should lose their place to the host's own sleep.

## Scope
In: how another player's avatar goes over to where a stalled host has set it on (`client/set_on.pmr`, `client/served.pmr`), and what a stall does to the time a gone player's seat is kept (`core/net/seating.pmr`).
Out: what goes over the wire; how long a seat is kept (B-G3PEQKOIY42HTHXI, the owner's).

## Context & constraints
- D-AGRXALHK7P2ESDDY and D-VEGHZUKPX6ACK7Q5 hold. The second says that the time a host stood still counts as no player's silence; the time a gone player's seat is kept was left out of that.
- Twice the top speed is the bound that `client/set_on_test.pmr` already asks for a single stall.

### Origin
Promoted from backlog: B-EQMLGK3NRKZ3OGRE What still shows for a moment when a silent host wakes. The seat's time comes from B-GVLLJULPPAY4LAQI.

### Notes
Found in U-FGOVZX3PCFHXYQBC and U-2HNYIQHEBZYSS7GV and their reviews, 2026-12-26. To mend:
- An avatar going over to a place that itself moves dashes at the end: a footman whose host stalls again 0.1 to 0.3 s after waking ran at 3 to 3.8 times his top speed for 3 or 4 frames, in 5 of 6 runs, and one of three wakes over a link with 5 % loss had 2.2 times. Ending the way by the speed as well as by the time would bound it.
- One who falls while going over slides the rest of the way as a corpse (read, not run).
- No test covers what `client/served.pmr` does with an avatar set on (the place, the heading, that the own avatar is left out), nor the rounding, the guard for newer states and the clamp of the last frame in `client/set_on.pmr`.

Dropped:
- At a wake every body steps on with the view clock and then stands for about 0.3 s, players and soldiers alike: the view clock's own way of finding the host's time again, the same for all, and short.
- After a one-way loss of 400 ms the avatar brakes twice, for about 3 ticks: too short to be worth a rule.
- A second hitch while the host still makes up the first has the avatar miss about 9 ticks, and a host whose ticks come 20 and 40 ms apart answers the hand 11 to 14 ms later: the price of D-AGRXALHK7P2ESDDY, which names it.

To be looked at, and mended only if something is wrong:
- Rewound blows at a wake and a machine that was suspended have not been tried.
- No test covers that client/main.pmr hands the camera's asks through controls::unheard and tells the host the look from before the silence.

## Next
A sonnet coder works on it on the branch a-host-that-stalls-again.

## Evidence

## Harvest
