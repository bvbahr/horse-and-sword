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
awaiting: owner
awaiting_since: 2027-01-02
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
Hold: The owner chooses on drive-calls/2027-01-02-lancers how a lancer strikes to the side (`turns`) and whether riders aim ahead (`aims-ahead`).

The sheet is on the shelf, drive-calls/2027-01-02-lancers/lancers.ask.json. The design, the trial's diffs, the tools and pictures are there too, a-lancer-turns/; the trial also lies uncommitted in the worktree.

- `turns`: a sonnet coder builds it after design.md, "What a coder must still do", once U-5WNCSXKY25VACZK4 has landed. Before it lands nothing may go through the horse that does not today; if that changes how he looks, the owner is shown it again. Of the 97 tests the trial fails, most come from the low thrust (2.4 cm too long) and from two stale test copies of poses.json.
- `aims-ahead` with `yes`: aiming-on-the-trial.diff goes in with it. It may set only the way of the blow, not the look: an older form made riders jerk by 27 to 30 degrees for one tick. Count the 90 battles anew.
- `today`: scrap with a decision record.
- If blows come to land by touch (U-MXSDZ3K3MW5UVCQC), count again: in 16 battles 14.2 % of the lancers' blows went home before and 12.3 % after.

## Evidence
- Counted over 270 battles on main: 54 % of the lancers' blows that reach somebody are drawn with more than 40 cm of air between the lance and the man (49 % in a charge). With the turning horses alone 52 %, so they do not cure it.
- The trial over 24 battles: 14.5 %, with the turning horses 8 % (1 % in a charge, 21 % outside). The poses alone change no battle; with the eyes kept on the man and the turning horses the blows that reach somebody go from 77,642 to 77,626 and those on a guard from 10,543 to 10,586.

## Harvest
