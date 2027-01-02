---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - It is counted how far from his horse's nose a lancer strikes, and how often he is drawn plainly beside the foe he hits
  - A lancer is seen to turn to the foe he strikes, his lance and shield with him, and nothing goes through the horse's neck or his own body
  - The place where a blow meets a guard or a body is the place where it is drawn (L-UJFFQI3NRMDSAH6M)
  - The owner has chosen, from clips and figures, how the lancer turns and whether riders aim ahead
  - check, check:traps, net:hash, save:resume and smoke pass, and a Windows run
---

# task/a-lancer-turns-to-the-foe-he-strikes

## Purpose
Whoever sees a lancer strike sees at whom. Today he sits straight with the lance over his horse's head, while the blow falls on a man who may stand up to 60 degrees to the side.

## Scope
In: how the lance's rig follows the way its rider faces, of soldiers, captains and the player; what of the battle's contact solids has to follow; whether riders of the computer's strike at where the foe will be.
Out: other blows for the lance, or a couched one (B-3G3MYWJ3FFC35SHS); how fast a horse turns (U-5WNCSXKY25VACZK4); when a rider begins his blow (U-5DMZRQ2MVQD7GUZA); the mounted bearer's guards (U-3YBTGW5EPMWV2GNU).

## Context & constraints
- The client knows how every living rider is turned against his horse (D-ENUIUY3IVI5AEW4W) and hands it on, but `client/poses.pmr#turn_of` uses it only for a rig with `leans`, and in `content/render/poses.json` only the mounted sword has them (since `bfbb6bec`). Two films of a lancer whose facing was 39 to 50 degrees apart were the same to the byte.
- Those leans lean as well as turn: the trunk follows the aim in full, and the rest goes from the upright pose to the leaning one between 25 and 50 degrees.
- Whether riders aim ahead was tried on top of U-5DMZRQ2MVQD7GUZA (shelf, a-charge-strikes/: aiming.diff, design.md, shots/). Over 90 unseen battles it gave 6 % more blows that hit, lancers at lancers 16 %. In 24 others the foe stood less far to the side as the blow fell, 17 degrees and not 26 at riders, 9 and not 16 at men on foot.
- How it looks is the owner's. agent2's held branches touch the poses of riders (U-3YBTGW5EPMWV2GNU), and so does the trial of the feet (U-INR47NXLQWOAJIFB).
- Promoted from B-BRIHUNNZICLVVS7S.

## Next
An opus designer counts where lancers strike, tries how the lancer turns and films it. Then a sheet to the owner, with the aiming.

## Evidence

## Harvest
