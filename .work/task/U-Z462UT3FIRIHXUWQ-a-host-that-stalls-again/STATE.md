---
phase: finalize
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
- Rewound blows at a wake and a machine that was suspended have not been tried. Looked at: a blow let go of at the wake is judged right; one let go of in the middle of the stall is B-BLXH45XCBN3FMAX2. A suspend was not tried, since it takes a machine that others use; by the library, Linux's clock stops in it, so its host sees no stall, and Windows' goes on.
- No test covers that client/main.pmr hands the camera's asks through controls::unheard and tells the host the look from before the silence. Dropped: it is one call of a function that has its tests, and a player would see its loss in the first silence.

## Next
Nothing is left: it landed as 35ef63e1 on 2027-01-01.

## Evidence
- The pace: `client/set_on_test.pmr` and `client/served_test.pmr`, over stalls in a row, lost states, long frames and a body let go of on the way. Peaks of a rider at 7.5 m/s before: 31 to 103 m/s; now none above 15.01. With real programs, a host held still twice in a row: a footman was over the bound in 14 of 300 frames before (fastest 6.44 m/s, bound 3.62), in none of 457 after; the shelf's joins/host-stalls-trial/. That trial ran on 43a9b23b, before the last two simplifications, which their tests cover. A rider never came near the bound in it.
- One who falls on the way lies where drawn; before, the corpse slid more than 10 m in a frame.
- The seat: `core/net/seating_test.pmr`, and through the host's loop `core/net/serve_test.pmr` (a join that waited out a stall, a stall given back once).
- Every mend was broken on purpose and its test failed.
- On 1cc38870: mise run check, check:traps (670 passed), smoke, net:hash the same at 1 and 4 threads, save:resume 300 of 300 ticks, the Windows run 53135043617.
- Reviewed by GPT 6.3 astra three times (the shelf's joins/reviews/host-stalls-again-r1.md to -r3.md): nothing open.

## Harvest
- [x] decision: D-FDPOV2PUHQMFUUE6 says the pace is what is held to, and that the way is the body's
- [x] decision: D-VEGHZUKPX6ACK7Q5 says the seat's time, and what comes before and after the socket
- [x] backlog: a blow let go of in mid-stall, B-BLXH45XCBN3FMAX2
- [x] backlog: B-RMOEWMKPQVWWENRO is done by the tests of the host's loop
