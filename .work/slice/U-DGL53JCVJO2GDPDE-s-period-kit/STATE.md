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

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
