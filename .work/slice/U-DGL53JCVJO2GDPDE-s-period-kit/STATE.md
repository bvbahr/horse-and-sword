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
awaiting: owner
awaiting_since: 2026-12-23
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
- content/render/corpses.json names the bodies' parts, cuts and falls, and the gore scenario's formation order numbers its dead so that each unit shows every cut it has; the rider has none for the legs.
- A corpse holds at most 44 blocks and a cut's (client/scenario_test.pmr); rider and horse share that.
- The owner approved the captains' crest and cloak on drive-calls/2026-12-20o-banners, and the riders of the study were shown for context only.
- The scripts that took the sheet's pictures are in gpc21:/scratch/agent2/horse-and-sword/U-DGL53JCVJO2GDPDE/tools (final.sh, sheet.py), with the old kit's content and the marks beside them; final.sh wants the build folder of the new client in new.out. Remove the folder when this slice is closed.

## Next
Hold: Which machine and which limits count for the time of a frame? The owner ruled out gpc21 for measurements on 2026-12-23 and named deb15.lan, whose graphics chip is about 14 times too slow (L-WIQTFDSEZWY7XQXT). Asked in chat on 2026-12-23.

Then the render gate runs on the machine they name, together with s-gore's. The old kit against the new was measured on gpc21 already. When the limits hold, finalize and close this slice, and remove gpc21:/scratch/agent2/horse-and-sword/U-DGL53JCVJO2GDPDE.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The spearman wears the levy's kit of the study and the swordsman the retainer's, in all three tiers, under their old ids. The rider has mail, a conical helmet and a cape on a horse with a saddle cloth and no barding; the bearers wear the retainer's kit; the captains keep their crest and the cloak in the seat's colours over mail. Looked at enlarged, front and back, standing, idling and in the co-op battle: no cross, heater shield or great helm is left on them. The arms on the banners are as they were.
- Blocks near / mid / far, before and now: spearman 18/4/2 and 24/5/2, swordsman 20/4/1 and 30/5/2, rider 21/4/2 and 28/5/2, horse 23/4/1 and 16/4/1. Rider and horse stay at 44 near blocks together, the most a corpse may hold. The visible area of every block of the spearman, the swordsman and the rider was counted from 36 sides: one showed nothing, the sword's grip inside the fist, and is gone; the helmet's point and the far rider's helmet are left to the nearer tiers.
- The blows and guards were looked at in the pose sheet, with the hands on the grips. The low guard's shield came 3 cm nearer the fist, which stuck through the round shield's thin face, and the lance ends at the thigh, which its butt went through.
- A cape is a part of its own (idle part `cape`): it goes with the torso in life, and a fall lays it flat, where it stood up from a man on his face. The cuts, stumps and sprawls in corpses.json are fitted to the new necks, sleeves and legs. The formation order of gore.json still makes every unit show every cut it has: head, both arms and both legs for spearman and swordsman, head and both arms for the rider, who has no leg cuts, as before.
- Marks tried on the round shields, in the side's trim colour: a band (one board painted, no block more), a diamond (one near block more) and a chevron (two more), each with one block more in the middle tier to be seen beyond 75 m; and painted in the shader, at no block more in any tier, rings and a whirl. The shield is boards turned by 45 degrees over one another, so the shader can paint only what repeats by 45 degrees. The game ships the plain shield until the owner chooses; the five marks, their shader code and the line-up are at f2a1510.
- The studies are out of the content: every look_* body, kind, rig, idle profile, scenario and camera, and the marks. idle.json is as it was before them, and the arena of the bench test is 20 MB: it was 16 before them, and the new bodies need 18. No line-up was kept: idle_closeup, idle_horses_closeup, pose_sheet and gore show the same bodies standing, riding, striking and dead.
- Found at a glance: the player's captain was shot from the follow camera in the colours of every seat, half of them among spearmen and half among swordsmen, old kit and new. Crest and steel helmet pick him out in all eight, and the edge of the cloak helps where it is bright; the black seat's crest is the weakest of the four shown beside the levies' dark caps, and there the helmet and the yellow edge carry it.
- `mise run net:hash` ends in 0x657a9f6485ec381b. The parts of the smoke that show the battle pass: stub, follow, command, melee, look, spectate, strike, join, resume. Look, spectate and strike failed when five parts ran at once on a host at load 44 (the host's clock fell behind: "seat 0 silent for 3s") and passed one at a time at load 34 to 43.
- `mise run check` passes on 4eec7a7, with the 78 tests of the client.
- An independent review of the branch and the draft sheet found nothing high or medium on the branch and seven medium points in the sheet's wording; it merged main into a throwaway copy without a conflict, where `mise run check`, net:hash and the whole smoke passed. Its low points on the branch are worked in, but for a test of the cape (D-D4FZG3W2Q7WUFBOS) and the ones that change nothing seen.
- Merged with main at 9493706, every gate passes: `mise run check` (55 tests of the core, 81 of the client), net:hash ending in 0x657a9f6485ec381b, save:resume and all parts of the smoke. Side by side at load 30 to 38 two things failed first, a core test on its 10 s limit and spectate on the first race of B-PCDNZZMLTQOVWUWB; run one at a time the check passed, and spectate passed twice.
- The reviewer looked at the corrected sheet once more and agrees with the first option of each question; the wording they still asked for is in it.
- The saddle cloth is 36 cm high, so the shader gives it its hem and folds up close as it does beyond 75 m.
- By the review's count from the body files, flat from the front, the share of a figure in its side's bright colour fell from 45 to 23 % for the swordsman and 32 to 3 % for the rider up to 75 m, and from 100 to 45 % and 90 to 37 % beyond 200 m. The sheet says so.
- Frame cost on gpc21, old kit (s-gore) against new, optimised builds, runs interleaved, medians of p50 / p99 in ms. Every run of these pairs is inside the limits (16.67 / 33.3), but the kit costs more than a tenth where the swordsmen fight:
  - render_bench tiered, host quiet (load under 3), 6 runs each: 1.69 / 4.83 and 1.32 / 5.07.
  - render_bench full, host quiet, 3 and 2 runs: 6.96 / 12.58 and 7.96 / 13.81; host busy (load 31 to 66), 5 and 6 runs: 13.17 / 21.43 and 14.16 / 21.73. Blocks 116,000 and 140,000.
  - render_gate_crush, host busy (load 39 to 68), 4 runs each: 8.18 / 18.91 and 9.09 / 23.39, the worst new run 32.31 at p99.
  - render_gate_follow, host busy (load 37 to 47), 3 runs each: 5.60 / 15.76 and 6.31 / 23.00; p99 was higher in all three pairs. Blocks 95,244 and 135,272.
  - render_bench fields spearmen and riders and no swordsman, whose near blocks grew the most (20 to 30), so the gates are the better measure of this kit. The host did not get quiet again for them in 45 minutes: their numbers want a run on a quiet host. A later run of the new kit in render_gate_crush, at load 49, went over the limit with 40.11 at p99; the old kit was not run at that moment.
  - The marks painted in the shader cost nothing that could be measured: in render_gate_crush the GPU's p50 was 3.60 and 3.95 ms with plain shields, 3.80 and 3.87 with rings, 3.83 and 3.96 with the whirl (load 30 to 49).
  - The heaviest frame of render_gate_follow has 47 of 5,000 soldiers in view and builds the near blocks of all: the tier goes by distance alone (tier_of in client/pose.pmr), seen or not.
- The owner on drive-calls/2026-12-22h-period-kit (2026-12-22): riders and bearers yes, as they are, "we'll revisit when we make real troop trees and actual equipment lists"; captains cannot have a look of their own, the mark tells players apart (D-POAL7IKML5WCRJDP); shields plain "for now" (B-NUBMPFSQ6WYGNGH4). Nothing is left to build.
- 2026-12-23, deb15.lan's graphics chip cannot judge this: 238 ms a frame at the median for 5,000 soldiers at 1920x1080, against a limit of 16.67 ms (L-WIQTFDSEZWY7XQXT).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: the lights bench and the hamlet scenes still show kinds in the old gear: levy_spearman, levy_swordsman, torchbearer and rider_torchbearer wear tabards with crosses and heater shields (gfx_bench_1k, gfx_bench_5k, gfx_bench_5k_night, idle_discipline, tod_hamlet, tod_lights_closeup)
- [x] backlog: the bannerman's flag of the stub scenes (idle_closeup) carries a cross; the standards seen in the co-op battle do not
- [x] backlog: a mark on the round shields, once the owner has chosen; f2a1510 has five. The middle tier's mark must stand 3 cm off the plate, not the 3 mm it has there, or it flickers beyond 75 m; the colours of a mark painted by the shader should come from sides.json's banner_trim, as f2a1510 has them in the shader
- [x] decision: D-72I46HZRUHYPB4CC still asks for heraldic caparisons and steel chamfrons on the shared heavy cavalry; the riders of around 830 have a saddle cloth and a bare horse, so that part is superseded by D-3VOD47REEAKK7P5Z
- [x] backlog: soldiers out of view within 75 m are built in full near blocks; a coarser tier for them (they still cast shadows) could take back what the period kit costs, whose p99 in render_gate_follow rose from 15.8 to 23.0 ms on a busy host
- [x] backlog: render_bench fields no swordsman, so it does not see what a swordsman costs
- [x] backlog: content names the pattern of a block (hem, cap, tunic, helmet side) instead of the shader guessing it from the block's size; the new kit's skirt hem, shoulder slabs, upper helmet cone and lying shields get the wrong one, and the saddle cloth got none until it was made 4 cm higher
- [x] learning: a block that shows from no side can be found by counting, per block, the first hits of rays from all around; the eye does not find it. Of 83 blocks one was hidden
- [x] learning: two blocks that lie 3 mm apart flicker beyond 75 m, so what a middle or far tier lays on a plate must stand 3 cm off it
