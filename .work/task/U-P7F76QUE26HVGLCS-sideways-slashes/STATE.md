---
phase: execute
parent: U-WHTJLQCFA5OJYVJM
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - Between the moment it is let go and the moment it lands, the edge of a one-handed slash travels level across the foe, from the right and from the left alike, with a shield and without, measured
  - Half raised, either slash is still told from the other, from a chop and from a thrust at the player's own starting camera, and no slash passes deeper through a comrade a metre beside, a raised shield or the striker's own body than on main
  - A stopped slash is seen stopping at the shield or the weapon that guards at least as often as on main, and what is blocked does not change
  - The owner has seen both slashes as clips, at true speed and slowed, and accepted them
awaiting: owner
awaiting_since: 2026-12-25
---

# task/sideways-slashes

## Purpose
The owner, on the clips of the parry (drive-calls/2026-12-25c-two-handed-guards-parry, 2026-12-25): "seeing this, i declare we need to do another pass on the 1h sideways (forehand/backhand) animations. The one I'm seeing in the clips here aren't actually sideways, but rather diagonal".

## Scope
In: the slash from the right and from the left of a sword in one hand, with a shield and without: wind-up, strike, follow-through; how far a guarding weapon goes out to meet them, where the new path asks for it.
Out: which blow is stopped by which guard, timing and reach, which are rules; chop and thrust; the guards at rest, which the owner has accepted; the spear, which has no slash.

## Context & constraints
- The path is diagonal because of the ranks: a slash swung wide passes through a comrade a metre beside, so the owner chose the one that goes up and over him (drive-calls/2026-12-22f-four-aims, slash-in-line). Their word now is about the strike, so the way over the comrade is left to the wind-up. If a level strike cannot spare the comrade as well, they choose between the two with pictures.
- A stopped blow is drawn against the guard that stops it, and a weapon that guards goes out to meet it (D-3OIKB6IBVTZERPZ5); both were measured with today's paths.
- The unit stands on guard-elbows, which holds the parry.

## Next
Hold: Level slashes, or slashes that spare the men beside: drive-calls/2026-12-25g-level-slashes/slashes.ask.json, questions forehand and backhand

On the answer: one fix round by the author (the forehand's spring back off a bare sword, the parry's reach against chops and thrusts, a test of the spring back), main with the bearers' swords brought in, the bearer's sword against his own pole measured again, net:hash, save:resume and smoke, then the merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- sideways-slashes ab39f77 (pushed, 2026-12-25), the author's figures, not yet reviewed. Off level across the foe: forehand 59 degrees on main, 7 to 8 now; backhand 37, 3 to 4 now; a second version that spares the men beside has 15 and 33. The four raised blows are told apart at both cameras. A comrade a metre beside, deepest: his raised shield 6.8 cm from the forehand (main none, sparing 1.2) and 7.3 from the backhand (main 2.2), at rest as main, all slashing together 0.3. That breaks the second criterion for a raised shield, which the owner decides on the sheet. Seen stopping, of 125: shields 106 to 119 and 118 to 124, shafts and bare swords 125, the mounted bearer's lance 103 to 25 from the right, who gets a sword. A bare sword goes out farther to parry and cuts up to 14 cm into its holder in a few places. check, save:resume and smoke pass, net:hash main's. Tools and clips: gpc21:/scratch/agent1/horse-and-sword/scratch/sideways-slashes/.
- Independent review of ab39f77 (2026-12-25): the code is sound and as small as it can be, nothing high; merge once the owner has chosen. Angles and stops hold when run again (shields 120 and 124, bare swords 125 and 125 of 125 with the levies' bearer's sword merged in). Corrected: 6.8 and 7.3 cm are in the raised arm of a neighbour without a shield; a raised shield is crossed by two fifths of the blade from the right and a fifth from the left, up to 3.8 cm into the arm behind it. Medium: out of step with a neighbour who strikes the other slash, the level backhand goes 8.1 cm into him in 9 of 34 timings, main never; the mounted bearer's lance is seen stopping 25 of 125 from the right, main 103, until he has a sword. Low, for the fix round after the owner's answer: a forehand on a bare sword springs back 40 % past its wind-up; parry_clear_m is one value for all, so chops and thrusts stopped by a weapon may be drawn otherwise, not measured; no test holds the spring back through the pose between. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/swords-review/.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: two poses cannot carry a level cut round a comrade, it needs one between; and the flatter a cut, the earlier it must be parried
- [ ] backlog: a trunk for the sword rig to put weight in the cut; the forehand's stop on a bare sword, caught near the hilt; the slashes seen from the player's own eyes
