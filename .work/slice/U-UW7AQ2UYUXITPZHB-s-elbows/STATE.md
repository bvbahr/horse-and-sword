---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - 'Every body that fights has arms that bend at the elbow: foot soldiers, riders, standard-bearers and captains, at rest, walking, riding, in every blow and guard, with no gap at an elbow and no block through another there'
  - 'The fallen keep whole arms: a cut takes the forearm and what it holds along with the arm, and nothing floats'
  - No study body, rig or scenario is left in the content, and the straight-armed rigs are gone
  - Posing and blocks are measured against the straight arms with 5,000 soldiers, and the render gate holds, here or in s-m2-gates if gpc21 is not quiet
  - The owner has seen the riders, captains and bearers in shots
awaiting: owner
awaiting_since: 2026-12-22
---

# slice/s-elbows

## Purpose
Give every fighter arms that bend at the elbow, as the owner chose on drive-calls/2026-12-22e-elbows (2026-12-22).

## Scope
In: a forearm on every body that fights, the poses of every rig for today's blows and guards, the fallen, and taking the study's bodies out of the content.
Out: slashes from the side (s-four-aims), knees, a side blow for the spear (the owner: no).

## Context & constraints
- Starts after s-period-kit is on main, whose bodies these are.
- The engine came with the study on the branch elbows-study: six limbs a rig (client/poses.pmr#LIMBS_MOST) and a blow that follows through. The study's two bodies and their rigs are out of the content.
- The scripts that work out the angles are in gpc21:/scratch/agent2/horse-and-sword/U-EOQTUGW5SDVVYXGT/study (arms.py, gen.py, keys.py; shoot.py and sheet.py take the stills). Remove the folder when both this slice and s-four-aims are closed.
- L-CNO665KPZQFQ3EXE: choose a blow's angles for the path between two poses.
- The study's cost: two more near blocks a soldier, about 0.4 ms of posing at 5,000, measured on a busy host.

## Next
Hold: the owner answers the sheet drive-calls/2026-12-22i-elbows-everyone

The sheet is on the shelf and asks whether the riders, captains and bearers look right, whether the foot spear's overarm stays with the elbow ahead or goes out to the side, and whether the horse stays without its girth and nose band. Then build what they change, or finalize. The render gate's strict limits need a quiet host (s-m2-gates).

## Evidence
Bodies, at the head of the branch:
- Forearms on all nine bodies that fight, both arms, near tier. The middle and far tiers have no block for an arm, so they are as they were. Near blocks: spearman 24 to 26, swordsman 30 to 32, rider 28 to 30, bannerman 34 to 36, standard_bearer 31 to 33, rider_standard 30 to 32, spearman_captain 28 to 30, swordsman_captain 30 to 32, rider_captain 28 to 30; horse 16 to 14.
- Rigs sword, spear and lance have six limbs each. elbow_levy, elbow_retainer, their kinds and rigs, and the straight-armed rigs are gone (`rg elbow_ content client` finds none).
- The three bearers have no rig, as on main: the client gives the standard to a soldier of the formation, who then holds no weapon. Their arms bend at rest, walking and riding; a blow they strike does not show (B-M7XL5VMHT45E7MDI).
- A fallen rider and horse stay at the 44 blocks a corpse may hold: the horse's girth and nose band paid for the two forearms.
- The mounted torchbearer's horse lost them too, though its rider got no forearms: all four mounted kinds ride the one body `horse`, so they share its blocks by construction.

Looked at, enlarged, front, sides and back: every body at rest; every blow (raised, wound up, on the way, landing, 90 and 190 ms on) and guard of the six bodies with rigs, on foot also while walking; riding; idle movement over 14 s; the dead with each cut and in gore's scene; the shipped pose_sheet, idle_closeup and idle_horses_closeup. The bannerman was not shot walking by itself (standard_bearer, with the same arms, was).
- Worked out from the content, at full walk, under every guard, in every blow and with both at once: the two halves of an arm part by 1.5 cm at most, inside a joint that lies 3.5 cm deep in both; a weapon leaves the middle of its hand by 3.7 cm at most. The weapon arm does not jump when a guard goes up or drops (with both arms stilled the sword's point jumped 20 cm, the spear's 16).
- In ranks at the formation's spacing (foot 1.0 by 1.1 m, riders 1.8 by 2.2), over every blow and its return, against the eight comrades around at rest, on guard and striking too: no weapon or arm goes through a comrade's body where main's does not. On both, a weapon runs through the right arm of the man ahead: in every blow but the foot spear's overarm if he stands still, in every blow if he strikes too.
- New against main: a weapon goes through the edge of a comrade's shield while it hangs at rest, not on guard. The foot spear's underarm crosses the shield to the right up to 4 cm inside its edge for 350 of 600 ms, deepest fully raised, the one ahead right for 50 ms before it lands, and the one behind right up to 4 cm for 60 ms; the sword's thrust crosses the shield to the right up to 3 cm inside its edge for 210 ms; its chop grazes the edge by 1 cm. On main the striker's bare arm stands in that shield, but no weapon.
- What still runs into the striker's own arm for a moment: the lance's butt lies 8.0 cm inside the sleeve as an underarm lands and 7.2 on the way back from an overarm (main 6.7); the foot spear's butt 7.2 cm in its overarm (main 7.0; the way with the elbow out 5.4); a sword's pommel 6 cm in the wrist, fully raised, landing and on the way back.

Tests:
- `mise run check` at 9010dbe: passes. Newly tested: which arm a guard or blow stills and when the walk's swing comes back (client/poses_test.pmr; it fails if a guard stills both arms, or a pose only the limb it moves). Closed elbows and whole cut arms are seen in the shots and worked out from the content; no test holds them.
- `mise run net:hash` at 9010dbe: 0x657a9f6485ec381b on 1 and 4 threads, as before the slice.
- `mise run smoke` at 9010dbe: every part passes in one run (load 6 to 22).

- An independent review found the guard's jump and the overarm that ran into comrades; it then checked both fixes by its own working-out and found nothing left of medium weight. What is small and left is in B-4IFO4I2FYWNAX6N3 and B-FVPBO7OS4SDUNMIY.
- At b346d58 every gate again, side by side at load 20 to 30: all pass but `mise run check`, where two network tests ran past their 10 s; it passes alone at 028e4c5.

Cost, main against the branch in alternate turns, 5,000 soldiers, 1080p, RTX 3080 Ti, host busy (load 7 to 32), so read the differences by turn and not the p99s:

| scene | posing p50, by turn | frame p50, by turn | GPU p50, by turn | most blocks |
|---|---|---|---|---|
| render_bench, tiers, 8 turns, load 13 to 32 | 1.42 to 1.56 ms, +0.02 | 2.12 to 2.33 ms, -0.01 | 1.15 to 1.15 ms, 0.00 | 52,089 to 54,527 |
| melee, tiers, 8 turns, load 11 to 30 | 7.89 to 6.00 ms, -0.14 | 10.11 to 7.64 ms, -0.07 | 3.97 to 4.04 ms, +0.15 | 85,275 to 90,685 |
| render_bench, all near, 3 turns, load 7 to 16 | 6.90 to 7.42 ms, +0.41 | 8.52 to 9.70 ms, +1.05 | 4.85 to 5.10 ms, +0.25 | 140,000 to 148,000 |
| melee, all near, 8 turns, load 9 to 30 | 9.59 to 9.98 ms, +0.41 | 12.37 to 12.55 ms, +0.18 | 5.56 to 5.86 ms, +0.16 | 135,000 to 145,000 |

- The melee scene holds blows and guards still, since main's stage cannot loop them. The costs were measured at d75e53f. What came after changes numbers in content, no block of a standing body, and one step of the code: posing reads the walk's swing for each limb of a body that moves, not once a body. That step was not measured.
- The render gate was not run: it wants a load under 2. Its limits (frame p50 16.67 ms, p99 33.3 ms) are far off here: 2.33 and 7.47 ms in render_bench with tiers.
- Two parts of the engine are used by no content on this branch: a blow's follow-through (client/poses.pmr#Follow) is there for s-four-aims, the stub's repeating blows (client/stub.pmr#Strikes) for filming blows. The first is tested, the second is not.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a pose stills the walk's swing of the whole arms it moves and of no other: a guard cuts its arm's swing, a blow fades its arm's as it is raised and gives it back as it recovers, and the other arm walks on; what a hand holds swings with its arm about the shoulder (client/poses.pmr#swing_left). With a bent arm the old swing pulled hand and grip apart, and stilling both arms made a walking swordsman's point jump 20 cm at every guard. The shield arm's own snap is B-4IFO4I2FYWNAX6N3
- [ ] decision: two forearms on a rider are paid for by the horse's girth and nose band, so a corpse keeps to 44 blocks; two more would add 12 MB to the room set aside for 100,000 agents and two blocks to pose and draw for every rider
- [ ] learning: a blow's end pose can also be written with the weapon a full turn further round, and a round shaft may lie in the hand at any turn about its own length; both are free and both choose the path. The rider's overarm swung its point over a metre out to the side until the full turn was tried (extends L-CNO665KPZQFQ3EXE)
- [ ] learning: look at a blow half raised and half recovered from the front: a point that strays sideways does not show from the side, nor in the poses held at either end
- [ ] learning: check a blow in ranks at the formation's spacing, not only alone, and against comrades at rest as well as on guard: a blow that reads well alone put its butt through the next man's chest. Measure how far a weapon stands out behind a shield, not how deep it lies in it: a board 5 cm thick never shows more than 2.5
- [ ] decision: the foot spear goes overarm with the elbow ahead, the spear in the arm's own plane, as the lance does. With the elbow out to the side, the study's own way, the butt went through the chest of the comrade to the right (33 cm of shaft, 47 to 86 ms into the blow) and the shaft through the face of the man ahead (16 cm of it, 42 to 112 ms after it lands), at the 1.0 by 1.1 m of line, block and column; this way clears both, as main did, for 7.2 cm of shaft in the sleeve instead of 5.4. The owner may still choose the other on the sheet (sheet/spear_overarm_two_ways.webp; its angles are in work/side/render/poses.json)
- [ ] backlog: B-M7XL5VMHT45E7MDI stands for the bearers only; the captains have their rigs
- [ ] backlog: s-four-aims should start from the scripts in gpc21:/scratch/agent2/horse-and-sword/U-UW7AQ2UYUXITPZHB/work (gen.py, keys.py, solve.py, check.py, gaps.py, paths.py, ranks.py, cross.py; shoot.py, moves.py), which know the lance and the bearers and check the path of a point; keep that folder until it is closed
