---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-23
success_criteria:
  - The three figures of the rabble's study strike overarm and underarm and hold a guard high, low, left and right with both hands on the shaft and no shield, in the game's own client
  - Along every blow, every guard and every change between them neither hand leaves the shaft by more than a hand's width, measured, and the weapon passes through their own body and the comrade beside no more than today's spear does
  - They stand, walk, fall and lie without a shield, and nothing of one is left hovering
  - Nothing of today's bodies moves, posing costs what it did, and mise run check passes; the work is on its branch, ready to join the rabble's bodies once the owner has chosen their looks
  - 'Second round, the owner''s ask of 2026-12-23: in all four guards the hands stand clearly farther apart on the shaft, at least half as much again as at dbc1219 and 60 cm or more where the arms reach, measured, and nothing touches deeper than it did there'
  - A straw hat on a fallen man lies down instead of standing on its brim
---

# task/both-hands-on-the-shaft

## Purpose
The rabble fight with a fork or a poor spear and no shield, so they need a rig that holds the shaft with both hands; none of the owner's open questions about the rabble's looks touches it.

## Scope
In: a rig in content/render/poses.json for a shaft held in both hands, its two blows, its four guards and the way back to rest; the three figures of the study with undyed cloth and no strip, near form only, to pose it on; how they stand, walk and fall.
Out: how the rabble show their side, their middle and far forms, their troop, sets and armour (U-UM3NY6QCEVFUO56I, after the owner's answer); a sword without a shield and the spar (U-WHTJLQCFA5OJYVJM); the rules, which are done.

## Context & constraints
- Split from U-UM3NY6QCEVFUO56I, which waits for the owner's choice of looks: whichever they choose, all three men hold a shaft in both hands and no shield. If the playtest of the four ways throws out the side guards, two poses go and the rest stays.
- The owner has seen these guards on a levy without his shield (drive-calls/2026-12-22f-four-aims, guards-spear-close.webp) and chose the narrower guard; the design is section 2 of U-WHTJLQCFA5OJYVJM's DESIGN.md. In its right guard the off hand is off the shaft.
- The figures: gpc21:/scratch/agent2/horse-and-sword/U-UM3NY6QCEVFUO56I/studies/work (rabble_fork_cloth, rabble_spear_cloth, rabble_hat_cloth).
- It joins the rabble's bodies on their branch, not main: a body no troop wears does not ship.

## Next
The owner looks at the four guards on the next sheet, with the touches that are left named; the work goes on in s-four-tiers, which holds the branch. Then this unit is finalized and closed.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on the branch both-hands, 467ad87 and 587eaee (pushed): rig both_hands, bodies rabble_fork, rabble_spear, rabble_hat, idle profile and corpse build rabble; no mechanism but a corpse part laid by its block's own roll. mise run check passed in the hook of both commits. The coder's measures, 314 paths a man at 60 frames a second: main hand 0.0 cm from the shaft, off hand at most 7.2 cm (blows from rest and changes of way), 4.2 cm (guards); wrong for a blow out of the high guard, see the review. Today's bodies: 0 pixels differ over 18 frames; posing 1,200 levies 2.56 ms before, 2.60 now at load 24 to 26, the new men 2.12.
- NOT met as written: the weapon touches a body on 190 to 222 of the 314 paths, today's spear on 77. It goes no deeper (2.5 cm) and clears sooner (longest 217 ms against 850, mostly 8 to 33 against 310), mostly on the weapon of the comrade to the left; but it brushes the man's own chest on 29 or 30 paths, up to 67 ms, which today's spear never does.
- Independent Opus review of 467ad87 and 587eaee: fix first. Right: level, by hand and over 120,000 blocks of today's corpses (0 differ); the joints; no shield left over; a player sees neither the touch of the own chest nor that of the comrade's weapon. Wrong: the changed test passes without the fix; the off hand leaves the shaft by 11.4 cm in an overarm blow drawn out of the high guard, which every soldier of the host does; the foe cannot see the raised underarm thrust. Lower: the chest turns over a belt that does not, the straw hat's brim stands on edge on a corpse.
- The fix round, c3065c4, c89cc9a, 06a4ccd, dbc1219 (pushed), as the coder reports it: a test that fails without the corpse fix (0.35 m) and passes with it; the off hand at most 7.2 cm from the shaft, a blow out of a guard included (was 11.4; the review below found a feint that goes further); wind-ups that show beside the foe's own helmet; belt and skirt turn with the chest. Not done: the straw hat's brim on a corpse, which needs a mechanism. Contacts with the corrected ways: 300 to 337 of 462 against 82 for today's spear, longest 275 to 358 ms against 858, deepest 3.2 cm against 2.5.
- The same reviewer's look at the fixes: merge, nothing open at medium or above. Confirmed: the test fails at 0.35 m without the fix; the off hand at most 7.2 cm off standing, 7.1 walking, 6.5 after a blow that is dropped; the two wind-ups differ more for the foe than today's spear does (2444 pixels against 1575 half raised, 3126 against 2385 raised), the raised underarm thrust the faintest; the longer touches do not show to a player. Low, left open: a player's quick feint (overarm, the high guard for 30 to 170 ms, overarm again) pulls the off hand 15.1 cm off for up to 117 ms (17.9 before the fixes), so dbc1219's "in any way of a fight" says too much; one blow turned into the other just after the high guard, 8.2 cm for 33 ms; the low guard of a man in the second rank goes 3 cm, 5 at most, into the man ahead on his left; the thigh shows 10 cm out of the skirt when he walks with his guard up.
- So the second criterion is not met as written, in that feint and in the number of touches. Whether it will do is the owner's call.
- Found when the owner's question was reviewed, not in the review of the rig: in a line, an enemy in front can hardly tell the low, left and right guards apart, where a spearman shows his shield (hold-foe-guards.webp beside the sheet). The question says so, and its second option asks for clearer guards. A touch is of more than 1 cm on 64 % of the ways tried, today's spear on 17 %.
- The owner on the hold (drive-calls/2026-12-23b-gear-and-tiers, question two-hands, 2026-12-23): 'overall, it's the right direction, but i'd like for the two-handed wield of a spear in the guard positions to have the hands more separated (more space between the grips)'. The sheet named the touches, the feint and the guards that are hard to tell apart in a line; they asked for none of those.
- Second round (d32a668, b2f6fa4, 2026-12-23, by its author's measure, not yet reviewed): the grips stand 63.4, 62.3, 66.9 and 66.7 cm apart in the high, low, left and right guard, where dbc1219 had 41.1, 32.4, 43.0 and 43.0; rest and blows as they were. The left hand leaves the shaft by 6.7 cm at most outside feints (7.2 before); a feint through the low guard opens it 11.1 cm (10.3) or 8.1 (5.5). No touch on a body or shield is deeper than at dbc1219, two weapon pairs are 1 mm deeper. A block may name what it lies as when its bearer falls, so the straw hat lies on its brim in all eight falls, with a test that fails without it. Today's bodies: 0 pixels differ in 18 frames. mise run check passes. Pictures in gpc21:/scratch/agent2/horse-and-sword/U-5V6M2L57BOD5YAUN/pictures/wide-grip.
- The second round's review (at b2f6fa4, 2026-12-23): the grips measured in the client's own posing are 63, 62, 67 and 67 cm apart (41, 32, 43, 43 before), today's corpses byte-identical, the hat's test fails without the fix. Two medium faults in the fix round: when the head is cut off the hat hangs at 1.7 to 1.9 m for 0.3 s instead of flying with it; and on an enemy's screen the side guards lean like rest (left 40 and right 37 degrees, 13 before, rest 49), while high and low read better than before. Low: the butt of a raised underarm thrust goes 6 cm into the man behind on the right in his low guard (1 before), against the criterion. A feint through the low guard moves the left hand 8.0 cm off by this measure (the author's 11.1 came of another model), and the hand still overlaps the shaft in every such frame. Pictures in gpc21:/scratch/agent2/horse-and-sword/U-5V6M2L57BOD5YAUN/grip-review/pics.
- The wider grip's fix round (3fb0741, 0fb5f11, 2026-12-23, by its author's measure, its one look under way): a cut-off head takes its straw hat along and the hat lies flat within 39 cm of it (up to 196 before); the side guards stand 19 and 18 degrees from upright on the enemy's screen (40 and 39 before, rest 49 and 46) with the hands 62 and 64 cm apart; the underarm's butt touches the weapon of the man behind by 0.9 to 1.4 cm and no longer his arm (7.2 cm before). New are touches of the overarm's butt up to 1.0 cm. Today's bodies are drawn as before, 0 pixels apart in 18 frames, and their corpses are byte-identical. mise run check passes. Pictures 7 to 9 in gpc21:/scratch/agent2/horse-and-sword/U-5V6M2L57BOD5YAUN/pictures/wide-grip.
- The one look at the fixes (at 0fb5f11, 2026-12-23): merge, nothing open at medium or above. Confirmed: the hat reads as falling off and lies flat, as deep in other parts as a cut head or a shield does today (11.6 cm against 12.0 and 11.8); the side guards lean 19 and 18 degrees, the hands 62 and 64 cm apart, no guard mistaken for rest or another at 1.6 and 4 m; today's bodies and their corpses unchanged. Low, left open: a drawn underarm passes up to 2.6 cm into the forearm or shaft of the man to the right in his low guard for half a second (0.6 cm at dbc1219), so the second round's 'nothing touches deeper' is not met there; the left guard hides the right upper arm from behind; a feint through the low guard opens the left hand by 9.2 cm. The branch joined s-four-tiers in d63299d; mise run check passes there. Pictures for the owner: gpc21:/scratch/agent2/horse-and-sword/U-5V6M2L57BOD5YAUN/pictures/wide-grip/7-enemy-camera-4m.png, 8-enemy-camera-1.6m.png and grip-review/pics/fix/own_camera.png beside it.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a guard falls in the same tick as the blow that ends it begins, so the two poses add up; a new rig is measured that way (L-X6K4IUBZWW7DFWH5)
- [x] backlog: a hat goes with the head until a fall lays it flat, as the cape does with the torso (rabble_hat's brim stands on edge), with the review's small findings (B-TYVB74JZPDT6UVLA)
- [x] learning: judge a guard from the enemy's own camera, behind and above him: a lean of 40 degrees like that of rest passed unnoticed at eye height (L-A7GTHJXKVVCEZZMC)
