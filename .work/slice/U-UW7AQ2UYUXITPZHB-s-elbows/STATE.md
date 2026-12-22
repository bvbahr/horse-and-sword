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
---

# slice/s-elbows

## Purpose
Give every fighter arms that bend at the elbow, as the owner chose on drive-calls/2026-12-22e-elbows (2026-12-22).

## Scope
In: a forearm on every body that fights, the poses of every rig for today's blows and guards, the fallen, and taking the study's bodies out of the content.
Out: slashes from the side (s-four-aims), knees, a side blow for the spear (the owner: no).

## Context & constraints
- Starts after s-period-kit is on main, whose bodies these are.
- The engine is ready on the branch elbows-study: six limbs a rig (client/poses.pmr#LIMBS_MOST), a blow that follows through, and two study bodies, elbow_levy and elbow_retainer, with rigs elbow_spear and elbow_sword for the four blows and two guards.
- The scripts that work out the angles are in gpc21:/scratch/agent2/horse-and-sword/U-EOQTUGW5SDVVYXGT/study (arms.py, gen.py, keys.py; shoot.py and sheet.py take the stills). Remove the folder when both this slice and s-four-aims are closed.
- L-CNO665KPZQFQ3EXE: choose a blow's angles for the path between two poses.
- The study's cost: two more near blocks a soldier, about 0.4 ms of posing at 5,000, measured on a busy host.

## Next
Give every body that fights its forearms: spearman, swordsman, rider, the two bearers and the three captains, in every tier that shows arms; then the rigs, the fallen, and out with elbow_levy, elbow_retainer and their rigs.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
