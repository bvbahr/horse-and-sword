---
created: 2026-12-31
---

# B-74CJU2CRP32MCQLY A player who joins again or waits for the first snapshot hears all that the host says

## Why
A join that goes wrong is now told to the player, but some of what can go wrong is not. A player who joins again during a battle and is refused goes on seeing that the host does not answer. A first snapshot of which some datagrams never arrive holds the join without a word. A host started anew without its save does not answer a player whose key it does not know, so they too read that it does not answer. While the player waits for the first snapshot, the host gives their soldier to the AI every 3 s, since a join said again does not count as hearing from them.

## Done-when
- A player refused when joining again during a battle reads why
- A join that never gets a whole first snapshot ends or says so
- A player who still joins keeps their soldier for as long as they are heard from
- The line about a silent host does not lie over the last rows of the controls card in the first 12 s

## Notes
- Found in the reviews of U-5PVN43U2HC7HESMF. All but the soldier given to the AI were so before that work too.
- `client/served.pmr` passes over Refused once there is a battle; `seating::sit` is where the host lapses the seat.
- The key file of a new host is written within one frame, which a slow disk makes long: small, look at it when the join is changed.
