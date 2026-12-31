---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A sword rider who rides straight at a man has him on the sword's side; lancers, and a rider with the man already to one side, ride as before, each held by a test
  - A test poses the four guards of bearer_horse_sword at every half degree of chest yaw from -60 to +60 and finds sword, arm and hand clear of horse, pole and body at each
  - A test turns the chest under a guard that is raised, changed, out at a slash or on its way back, at up to 800 degrees a second, and finds no drawn frame inside horse, pole or body
  - In the 27 recorded battles of the review of U-FBXKSOR4MSQDLKQC no frame with a guard up has sword or arm deeper than 0.5 cm in horse, pole or body (0.73 % of the frames inside, at worst 17 cm, before)
  - Parry stays at 72/75 and 73/75 or better, the side guards still go out to the man's side, and an unmet slash costs no more than 5.3 ms in all on deb38
  - All other kinds are drawn as before; mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass
---

# task/mounted-guard-clear

## Purpose
The mounted bearer's guards still put his sword into the horse or his own body in 0.7 % of the frames in which he holds one. `U-FBXKSOR4MSQDLKQC` promised that this never happens; this task mends it, whether the owner lets him into the game before or after.

## Scope
In: the turns of the right, low and left guard of `bearer_horse_sword` in `content/render/poses.json` (and its copies in `core/net/testdata/sideways/` and `dev/fit_arms/`); how a guard glides while the chest turns (`client/glide.pmr`, `client/pose.pmr`, `client/parry.pmr`); their tests.
Also in, after the guards (the owner, 2026-12-31): a sword rider who rides straight at a man passes so that the man is on the sword's side (`ride_beside` in `core/battle/sim.pmr`); lancers ride as they do.
Out: the rest of `core/battle/`; how other kinds are drawn; the bearer's own blows; how a hit or a block shows (the owner's sheet); capes in the horse's back.

## Context & constraints
- Branch `mounted-guard-clear` in `gpc21:/scratch/agent2/horse-and-sword/mounted-guard-clear`, cut from `mounted-bearer-sword` at `aa7503a0`. It lands with or after that branch, never before.
- Three causes, measured over 27 battles (scripts and logs in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-review3/`): a still guard where the pose blends between upright and leaning, chest at 25 to 50 degrees (right +31.25 to +34.75, 5.21 cm; low in three stretches from -25.25 to -32.75, 1.67 cm; left -33.25 to -33.75, 0.42 cm); a guard raised or changed while the chest swings at 200 to 800 degrees a second (17 cm); a guard out at a blow or on its way back (12.9 cm).


## Next
A coder works on the branch. Then review, one fix round at most, gates on the merged code. The owner has let the mounted bearer into the game (2026-12-31), so it lands right after him. The side he passes on follows on the same branch, by the same coder.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
