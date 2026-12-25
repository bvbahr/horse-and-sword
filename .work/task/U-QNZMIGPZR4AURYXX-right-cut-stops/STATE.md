---
phase: finalize
parent: U-WHTJLQCFA5OJYVJM
owner:
  - claude
created: 2026-12-25
success_criteria:
  - A stopped slash from the right is seen stopping over the whole cover, at shaft and bare sword alike, or the owner has taken it as it is
  - The slash from the left is seen stopping as often as before, a stop at a shield does not change, and nothing passes deeper through a comrade or the striker's own body than on main
  - The owner has seen the new pictures and accepted them before it goes to main
---

# task/right-cut-stops

## Purpose
A slash from the right that a man without a shield blocks is often drawn going through him, so a player reads a hit where there was a block.

## Scope
In: the path of the slash from the right, or the left guard, for a shaft in both hands, a sword without a shield and a standard bearer; where the blow is drawn stopping.
Out: what is blocked, which is right already; the slash from the left and stops at a shield, which work.

## Context & constraints
- The owner has said yes to both the slash and the left guard as they are, so they see the new pictures before either changes on main.
- A blow is drawn against the kind of guard that stops it (D-3OIKB6IBVTZERPZ5), and one who bears a standard guards with his weapon alone.

### Origin
Promoted from backlog: B-CFZICFEV4EO5XP6M A slash from the right that a guard without a shield stops is seen stopping over less than half its cover

### Why
A slash from the right that a guard without a shield stops is drawn stopping only where the blade's path meets the guarding weapon. That is 214 of 500 places tried round a shaft and 49 of 125 round a bare sword, all within the 60 degrees the guard covers; elsewhere the blade swings through a man who takes no harm. From the left it is 464 of 500 and 89 of 125. In 48 of the 500 the shaft also passes through the striker's own shield, at 0.8 m.

A player who sees a blade pass through a foe that is unhurt reads a fault, not a guard.

### Done-when
- A stopped slash from the right is seen stopping over the whole cover, at shaft and bare sword alike, or the owner has taken it as it is

### Notes
- Found by the review of the finished rabble (U-UM3NY6QCEVFUO56I, 2026-12-24); it was so for the bare sword the owner accepted. No cheap fix was found: the blow's path or the guard's lean has to change.
- No test poses a sword against a shaft held in both hands; add one with the fix.
- It goes to the owner on the next sheet.
- Asked as right-cut on drive-calls/2026-12-24a-rabble-guards-frame.
- Counted again on 3121780 (2026-12-24): of the slashes from the right that do not stop, the blade ends in the body in 228 of 858 at a shaft and 87 of 228 at a sword; the others go past the weapon. Face to face the player's own fighter hides most of it from the starting camera; it shows in the men beside. Asked as right-cut on drive-calls/2026-12-24a-rabble-guards-frame, with a picture of the fault.


## Next
Reviewed at f1883a8 on guard-elbows (pushed): merge yes, after the owner's yes on the sheet drive-calls/2026-12-25c-two-handed-guards-parry, whose words the reviewer confirms now. If they want the mounted bearer to swing less, it is his reach in content/render/poses.json (bearer_lance, parry), and it need not hold the merge. own-arms changes the same loop in client/pose.pmr (who is unseen): whichever merges second takes both, and stop_blows must not skip the own body then.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, 31d78cc, by its author's measure, not yet reviewed: a stopped slash from the right is drawn stopping in 481 of 500 places at a shaft in both hands (main 214, the new hold alone 158), 125 of 125 at a bare sword (49), at a bearer with a sword (49) or a spear (73), 109 at a mounted bearer (41); from the left in all of them (main 464 of 500 and 89, 90, 116 of 125). At a shaft the 19 misses go past the man, none through him. Stops at a shield are main's in all 2,100 places. The bearer's club on bearer-rules, from a scratch copy: 122 and 125. Posing 5,000 men 3.37 ms against 3.26 with nobody fighting, 11.5 against 18.8 with 2,500 stopped, four pairs at a load of 20 to 49. NOT met: 'nothing passes deeper than on main': the bearer's spear lies up to 14.5 cm in a striker close up (8.2), the shaft up to 7.3 (6.2), and the guarding shaft still lies in the striker's own shield in 50 of 500 places (52). check, net:hash, save:resume and smoke pass. Pictures 8 to 11: gpc21:/scratch/agent1/horse-and-sword/scratch/guard-elbows/pictures.
- 2026-12-25, review of 910deb7 (31d78cc with main in it): not yet to be merged. Confirmed: 117 of 125 places at the spear in both hands, 125 at the bare sword and at a bearer with a spear, 109 at the mounted bearer, all from the left. Those counts have the striker first in the list; with the holder first the guard is a frame late, so at 60 frames a second 13 places against 6 at a shaft are more than 5 cm apart when the blow stops. The whole move takes 0.4 s. check, net:hash (main's), save:resume and smoke pass on 910deb7. Not measured by anyone: whether the changed guards are told apart as early as before. Parts: gpc21:/scratch/agent1/horse-and-sword/scratch/guard-elbows-review.
- 2026-12-25, fix round f1883a8, by its author's measure: guards are settled before anyone is drawn, so both orders give the same picture in 4,500 runs at 30, 60 and 144 frames a second, and the new test fails on 910deb7. Stops from the right 484 of 500 at a shaft, 125 of 125 at a sword and at a bearer's spear, 103 at the mounted bearer (main 214, 49, 73, 41); every place main stops is still stopped. The slash cuts less into a man on foot than on main; into a rider from the left at 75 places against 70, less deep (8.7 cm, 14.5). NOT met: a bearer's weapon touches the gear of a comrade a metre beside by up to 3 cm (main nothing), never his body; the mounted bearer's own lance dips up to 7.5 cm into himself or his horse (main 0); a guarding weapon lies up to 14.5 cm in a striker at 0.65 to 0.8 m (8.2). Posing with 2,500 weapon guards 8.2 ms against 14.2, with nobody fighting 2.50 against 2.37. check, net:hash, save:resume and smoke pass.
- 2026-12-25, last look by an independent reviewer at f1883a8: both orders the same to 0.000 m at 125 places, four holders, 30, 60 and 144 frames a second; no jump when the striker's blow goes, he turns away, the guard drops or a second one strikes. Below medium and left: the mounted bearer's swing reads as a flick at true speed (upright to steeply across in 0.1 s) and depends a little on the frame rate; the test covers 60 frames a second and one striker only; 0.13 ms more posing at 5,000 men with nobody fighting, for a second walk over all agents.
- The owner on drive-calls/2026-12-25c-two-handed-guards-parry (2026-12-25): the parry is good. Of the mounted bearer they want slow clips before they choose, so his swing goes to main as built and stays open in B-4XRPNS5YBF2PVHXB. That the sideways slashes look diagonal is U-P7F76QUE26HVGLCS.
- 2026-12-25, bc1ae2d (main with the soldiers' brains brought in, no conflict): mise run check, net:hash (main's hash at one and four threads), save:resume and smoke pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a weapon that guards goes out to meet the slash it stops, so the slash and the guards at rest keep their looks; how far is content of each rig (D-2SOAG5C5F64A75TA)
- [x] learning: only the left and the right guard stop slashes, and only swords slash from the side, so a new weapon's guard is tried against swords alone (in D-2SOAG5C5F64A75TA)
- [x] backlog: stop_blows walks and copies every agent a second time each frame, 0.13 ms at 5,000 men; by reference it would cost less (noted on B-FG3FZNVCRCBYMZAS)
