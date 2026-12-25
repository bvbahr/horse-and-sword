---
phase: execute
parent: U-WHTJLQCFA5OJYVJM
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - 'A one-handed slash is a racket stroke (the owner, 2026-12-25): wound up with the elbow down, the forearm level and the blade upright, the fist travels level from release to follow-through, the blade crosses the foe level, and each slash ends about where the other begins, with a shield and without, measured'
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
- The path is diagonal because of the ranks: a slash swung wide passes through a comrade a metre beside, so the owner chose the one that goes up and over him (drive-calls/2026-12-22f-four-aims, slash-in-line). Shown a level strike with a high wind-up and one that spares the comrade (drive-calls/2026-12-25g-level-slashes), they took neither: the whole stroke is level. What that costs a comrade beside is measured, and shown to them if it is more than on main.
- A stopped blow is drawn against the guard that stops it, and a weapon that guards goes out to meet it (D-3OIKB6IBVTZERPZ5); both were measured with today's paths.
- The unit stands on guard-elbows, which holds the parry.

## Next
Hold: the racket stroke and which gives way, stroke or guards: sheet drive-calls/2026-12-25h-racket-stroke (http://10.11.1.21:8765/_/s/yn2lfqiuke)

After a yes: the side guards lower (shields, and a lone sword against a cut from the right), stops, parry, ranks out of step, less of the own shield in the man on the left if it can be had, and the review's low findings; then main in (content/render/poses.json clashes: take the bearer's side), the bearers' sword against the pole again, merge, and close with four-aims.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- sideways-slashes ab39f77 (pushed, 2026-12-25), the author's figures, not yet reviewed. Off level across the foe: forehand 59 degrees on main, 7 to 8 now; backhand 37, 3 to 4 now; a second version that spares the men beside has 15 and 33. The four raised blows are told apart at both cameras. A comrade a metre beside, deepest: his raised shield 6.8 cm from the forehand (main none, sparing 1.2) and 7.3 from the backhand (main 2.2), at rest as main, all slashing together 0.3. That breaks the second criterion for a raised shield, which the owner decides on the sheet. Seen stopping, of 125: shields 106 to 119 and 118 to 124, shafts and bare swords 125, the mounted bearer's lance 103 to 25 from the right, who gets a sword. A bare sword goes out farther to parry and cuts up to 14 cm into its holder in a few places. check, save:resume and smoke pass, net:hash main's. Tools and clips: gpc21:/scratch/agent1/horse-and-sword/scratch/sideways-slashes/.
- Independent review of ab39f77 (2026-12-25): the code is sound and as small as it can be, nothing high; merge once the owner has chosen. Angles and stops hold when run again (shields 120 and 124, bare swords 125 and 125 of 125 with the levies' bearer's sword merged in). Corrected: 6.8 and 7.3 cm are in the raised arm of a neighbour without a shield; a raised shield is crossed by two fifths of the blade from the right and a fifth from the left, up to 3.8 cm into the arm behind it. Medium: out of step with a neighbour who strikes the other slash, the level backhand goes 8.1 cm into him in 9 of 34 timings, main never; the mounted bearer's lance is seen stopping 25 of 125 from the right, main 103, until he has a sword. Low, for the fix round after the owner's answer: a forehand on a bare sword springs back 40 % past its wind-up; parry_clear_m is one value for all, so chops and thrusts stopped by a weapon may be drawn otherwise, not measured; no test holds the spring back through the pose between. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/swords-review/.
- The owner on drive-calls/2026-12-25g-level-slashes (2026-12-25), both slashes: change. "no, the slashes shall start levelled, travel horizontally only, and ends levelled. Take the forehand slash as an example: 1) start with the elbow generally straight down, and the forearm pointing straight out, and the grip+blade is generally vertical (upward facing) 2) slash it across 3) end more or less in the backhand position. think of it like a good strike with a tennis racket"; backhand: "again, think of it like a tennis racket, a backhand striking the tennis ball". ab39f77 was level only across the foe: the fist was wound up above the shoulder and dropped.
- The racket stroke's poses (2026-12-25), the author's figures, not reviewed and not committed (copy: gpc21:/scratch/agent1/horse-and-sword/scratch/sideways-slashes/racket-step-a.patch): from release to follow-through the fist rises and falls 4.6 cm from the right and 4.3 from the left (main 37 and 24, turned down 51 and 13), the tip crosses the foe 1 degree off level, 7 at worst, and each ends within 3 degrees of the other's wind-up; the four raised blows are told apart. The blade crosses at 1.2 m, under the shield held against it (from 1.24 m up), so two tests of stops and parry fail until the side guards come down or the stroke goes up. A comrade a metre beside, at rest: 4 cm deep from the right and 2 from the left, main none; that breaks the second criterion, which the owner decides on the sheet. The own shield swings aside. From the striker's own eyes only the tip shows, along the lower edge; from behind his back hides the level part.
- The review of the sheet and the poses (2026-12-25): the fist, the level blade over the foe, the heights and the ends hold when measured again; lowering the side guards 15 to 20 cm is right, for the shields and a lone sword against a cut from the right (a lone sword on the left and a two-handed shaft reach low enough), and it sets them better apart from the high guard. Before the owner looks: the backhand's tip is 1.08 m out at the hit and past the foe's middle (forehand 1.37, main 1.40); the blade falls outward to the side over 390 of 450 ms, where a racket's head is laid back; forearm and hilt go 7 to 8 cm into the arm of a man at rest on the right, 8.2 cm of blade into a raised one (main at most 1.9 and 4.8). Files: gpc21:/scratch/agent1/horse-and-sword/scratch/swords-review/racket/.
- The racket stroke mended (2026-12-25), measured by the author and again by the reviewer on other scripts, not committed (copy: gpc21:/scratch/agent1/horse-and-sword/scratch/sideways-slashes/racket-step-a-2.patch; the version laid right back: content-back beside it): at the hit the tip is 1.40 m out from the right and 1.42 from the left, within 12 cm of the middle of a foe 1.3 m away (the last version's backhand 1.08 and 54 cm); the fist rises and falls 4.7 and 5.6 cm; the blade is within 15 degrees of level about 60 ms after release, a third of the way, and within 2 over the foe; each ends within 3 degrees and 2.5 cm of the other's start. A comrade a metre beside: blade 3.2 cm at most into men at rest (main none), 7.3 cm into a raised arm on the right for 40 ms, 8.2 into one on the left for 25 ms; the striker's own shield, swung aside, 8.2 cm through the sword arm and 6.6 into the trunk of the man on the left for up to 0.58 s (main 2.2), in the last version too, unmeasured until now. That breaks the second criterion, which the owner decides on the sheet. The same two tests fail until the side guards come down. A swing laid right back goes 13.4 cm into the head of the man on the right. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/swords-review/racket/ (hit.py, mates.py).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: two poses cannot carry a level cut round a comrade, it needs one between; and the flatter a cut, the earlier it must be parried
- [ ] backlog: a trunk for the sword rig to put weight in the cut; the forehand's stop on a bare sword, caught near the hilt; the slashes seen from the player's own eyes
