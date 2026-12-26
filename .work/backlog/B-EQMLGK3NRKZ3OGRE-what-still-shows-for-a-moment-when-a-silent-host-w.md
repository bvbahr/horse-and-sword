---
created: 2026-12-26
---

# B-EQMLGK3NRKZ3OGRE What still shows for a moment when a silent host wakes

## Why
When a host that stood still wakes, the avatars now go on evenly on every screen. What is left shows seldom and for a few frames, on a host that stalls again and again, or is held by no test.

## Done-when
- Each line below is mended or dropped on purpose

## Notes
- At a wake every body on the screen steps on with the view clock and then stands for about 0.3 s, players and soldiers alike, as before the avatars were mended.
- An avatar going over to a place that itself moves dashes at the end: a footman whose host stalls again 0.1 to 0.3 s after waking ran at 3 to 3.8 times his top speed for 3 or 4 frames, in 5 of 6 runs, and one of three wakes over a link with 5 % loss had 2.2 times. Ending the way by the speed as well as by the time would bound it.
- One who falls while going over slides the rest of the way as a corpse (read, not run).
- No test covers what `client/served.pmr` does with an avatar set on (the place, the heading, that the own avatar is left out), nor the rounding, the guard for newer states and the clamp of the last frame in `client/set_on.pmr`.
- After a one-way loss of 400 ms the avatar brakes twice, for about 3 ticks.
- A second hitch while the host still makes up the first, or one of a host that is always late, has the avatar miss about 9 ticks (2.5 m riding).
- A host whose ticks come 20 and 40 ms apart answers the hand 11 to 14 ms later than one whose ticks are even.
- Rewound blows at a wake and a machine that was suspended have not been tried.
- No test covers that client/main.pmr hands the camera's asks through controls::unheard and tells the host the look from before the silence.
- From U-FGOVZX3PCFHXYQBC and U-2HNYIQHEBZYSS7GV and their reviews, 2026-12-26.
