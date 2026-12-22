---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - In the game, spearmen are levies and swordsmen retainers in the kit of around 830, and riders, standard bearers and captains wear gear that belongs with it, with no crosses or knightly gear
  - Every blow, guard, idle movement and cut works on the new bodies, shown by the pose tests and by shots of the pose and gore scenarios
  - The frame cost on gpc21 is measured against the old kit in interleaved runs, and the render gate's limits hold
  - 'The owner judges on a sheet what the first one left open: riders, captains, bearers and marks on the round shields'
---

# slice/s-period-kit

## Purpose
The soldiers of the game wear the kit of around 830 that the owner chose (D-3VOD47REEAKK7P5Z), before the gates measure the melee and the owner plays it.

## Scope
In: the bodies of the spearman and the swordsman from the studies look_period_levy and look_period_retainer; the rider, his horse, the standard bearers and the captains in gear that belongs with them, the captains keeping the crest and cloak the owner approved; marks on the round shields, tried beside the plain ones; the corpses, cuts, poses and idle movement that go with the bodies; taking the studies out of the content.
Out: new block shapes, moving cloaks and elbows (U-EOQTUGW5SDVVYXGT); soldiers of one formation differing (U-QV3VLZE767BUNQKJ), so every levy wears one kit here; other peoples' kits (B-RM66XOYVQ7U7MLVH).

## Context & constraints
- The bodies keep their ids, which name the weapon and not the kit, so the battle, the scenarios and the poses do not change. The build stays: joints, hands and weapon grips where they are.
- The battle must not change by it: net:hash ends in 0x657a9f6485ec381b.
- The shader picks cloth, limb, helmet and blade patterns by block size, so a new size can lose its pattern without an error.
- content/render/corpses.json names the bodies' parts, cuts and falls, and the gore scenario's formation order numbers its dead so that each unit shows every cut.
- A corpse holds at most 44 blocks and a cut's (client/scenario_test.pmr); rider and horse share that.
- The owner approved the captains' crest and cloak on drive-calls/2026-12-20o-banners, and the riders of the study were shown for context only.

## Next
Dress the bodies, measure the frame, and put the riders, captains, bearers and shield marks on a sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The spearman wears the levy's kit of the study and the swordsman the retainer's, in all three tiers, under their old ids. The rider has mail, a conical helmet and a cape on a horse with a saddle cloth and no barding; the bearers wear the retainer's kit; the captains keep their crest and the cloak in the seat's colours over mail. Looked at enlarged, front and back, standing, idling and in the co-op battle: no cross, heater shield or great helm is left on them. The arms on the banners are as they were.
- Blocks near / mid / far, before and now: spearman 18/4/2 and 24/5/2, swordsman 20/4/1 and 30/5/2, rider 21/4/2 and 28/5/2, horse 23/4/1 and 16/4/1. Rider and horse stay at 44 near blocks together, the most a corpse may hold. The visible area of every block of the spearman, the swordsman and the rider was counted from 36 sides: one showed nothing, the sword's grip inside the fist, and is gone; the helmet's point and the far rider's helmet are left to the nearer tiers.
- The blows and guards were looked at in the pose sheet, with the hands on the grips. The low guard's shield came 3 cm nearer the fist, which stuck through the round shield's thin face, and the lance ends at the thigh, which its butt went through.
- A cape is a part of its own (idle part `cape`): it goes with the torso in life, and a fall lays it flat, where it stood up from a man on his face. The cuts, stumps and sprawls in corpses.json are fitted to the new necks, sleeves and legs. The formation order of gore.json still makes every unit show every cut: head, both arms and both legs for spearman, swordsman and rider.
- Marks tried on the round shields, in the side's trim colour: a band (one board painted, no block more), a diamond (one near block more) and a chevron (two more), each with one block more in the middle tier to be seen beyond 75 m; and painted in the shader, at no block more in any tier, rings and a whirl. The shield is boards turned by 45 degrees over one another, so the shader can paint only what repeats by 45 degrees. The game ships the plain shield until the owner chooses; the five marks, their shader code and the line-up are at f2a1510.
- The studies are out of the content: every look_* body, kind, rig, idle profile, scenario and camera, and the marks. idle.json is as it was before them, and the arena of the bench test is 20 MB: it was 16 before them, and the new bodies need 18. No line-up was kept: idle_closeup, idle_horses_closeup, pose_sheet and gore show the same bodies standing, riding, striking and dead.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
