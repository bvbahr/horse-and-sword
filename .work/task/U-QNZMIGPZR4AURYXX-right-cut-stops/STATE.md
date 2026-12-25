---
phase: execute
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
Built on guard-elbows (31d78cc, main brought in at 910deb7, pushed): a weapon that guards goes out to meet the slash it stops. One independent review of it and of U-5V6M2L57BOD5YAUN runs (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-guards-review.md), with the owner's sheet /opt/coding/share/horse-and-sword/drive-calls/2026-12-25c-two-handed-guards-parry/guards.ask.json. Then the sheet goes out, and main only after the owner's yes.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, 31d78cc, by its author's measure, not yet reviewed: a stopped slash from the right is drawn stopping in 481 of 500 places at a shaft in both hands (main 214, the new hold alone 158), 125 of 125 at a bare sword (49), at a bearer with a sword (49) or a spear (73), 109 at a mounted bearer (41); from the left in all of them (main 464 of 500 and 89, 90, 116 of 125). At a shaft the 19 misses go past the man, none through him. Stops at a shield are main's in all 2,100 places. The bearer's club on bearer-rules, from a scratch copy: 122 and 125. Posing 5,000 men 3.37 ms against 3.26 with nobody fighting, 11.5 against 18.8 with 2,500 stopped, four pairs at a load of 20 to 49. NOT met: 'nothing passes deeper than on main': the bearer's spear lies up to 14.5 cm in a striker close up (8.2), the shaft up to 7.3 (6.2), and the guarding shaft still lies in the striker's own shield in 50 of 500 places (52). check, net:hash, save:resume and smoke pass. Pictures 8 to 11: gpc21:/scratch/agent1/horse-and-sword/scratch/guard-elbows/pictures.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a weapon that guards goes out to meet the slash it stops, so the slash and the guards at rest keep their looks; how far is content of each rig
- [ ] learning: only the left and the right guard stop slashes, and only swords slash from the side, so a new weapon's guard is tried against swords alone
