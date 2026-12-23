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
The one fix round runs (coder), then the same reviewer looks at the fixes only; then it waits on its branch for the rabble's looks. For the owner with those looks: both hands at rest and walking, both wind-ups seen by the foe, the landed thrust that comes out of the target's back.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on the branch both-hands, 467ad87 and 587eaee (pushed): rig both_hands, bodies rabble_fork, rabble_spear, rabble_hat, idle profile and corpse build rabble; no mechanism but a corpse part laid by its block's own roll. mise run check passed in the hook of both commits. The coder's measures, 314 paths a man at 60 frames a second: main hand 0.0 cm from the shaft, off hand at most 7.2 cm (blows from rest and changes of way), 4.2 cm (guards); wrong for a blow out of the high guard, see the review. Today's bodies: 0 pixels differ over 18 frames; posing 1,200 levies 2.56 ms before, 2.60 now at load 24 to 26, the new men 2.12.
- NOT met as written: the weapon touches a body on 190 to 222 of the 314 paths, today's spear on 77. It goes no deeper (2.5 cm) and clears sooner (longest 217 ms against 850, mostly 8 to 33 against 310), mostly on the weapon of the comrade to the left; but it brushes the man's own chest on 29 or 30 paths, up to 67 ms, which today's spear never does.
- Independent Opus review of 467ad87 and 587eaee: fix first. Right: level, by hand and over 120,000 blocks of today's corpses (0 differ); the joints; no shield left over; a player sees neither the touch of the own chest nor that of the comrade's weapon. Wrong: the changed test passes without the fix; the off hand leaves the shaft by 11.4 cm in an overarm blow drawn out of the high guard, which every soldier of the host does; the foe cannot see the raised underarm thrust. Lower: the chest turns over a belt that does not, the straw hat's brim stands on edge on a corpse.
- The fix round, c3065c4, c89cc9a, 06a4ccd, dbc1219 (pushed), as the coder reports it: a test that fails without the corpse fix (0.35 m) and passes with it; the off hand at most 7.2 cm from the shaft, a blow out of a guard included (was 11.4); wind-ups that show beside the foe's own helmet; belt and skirt turn with the chest. Not done: the straw hat's brim on a corpse, which needs a mechanism. Contacts with the corrected ways: 300 to 337 of 462 against 82 for today's spear, longest 275 to 358 ms against 858, deepest 3.2 cm against 2.5.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: a guard falls in the same tick as the blow that ends it begins, so the two poses add up; a new rig is measured that way
- [ ] backlog: a hat goes with the head until a fall lays it flat, as the cape does with the torso (rabble_hat's brim stands on edge)
