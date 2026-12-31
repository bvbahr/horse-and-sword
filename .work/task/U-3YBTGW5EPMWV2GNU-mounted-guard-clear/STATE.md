---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A test poses the four guards of bearer_horse_sword at every half degree of chest yaw from -60 to +60 and finds sword, arm and hand clear of horse, pole and body at each
  - A test turns the chest under a guard that is raised, changed, out at a slash or on its way back, at up to 800 degrees a second, and finds no drawn frame inside horse, pole or body
  - In the 27 recorded battles of the review of U-FBXKSOR4MSQDLKQC no frame with a guard up has sword or arm deeper than 0.5 cm in horse, pole or body (0.73 % of the frames inside, at worst 17 cm, before)
  - Parry stays at 72/75 and 73/75 or better, the side guards still go out to the man's side, and an unmet slash costs no more than 5.3 ms in all on deb38
  - All other kinds are drawn as before; mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass
awaiting: owner
awaiting_since: 2026-12-31
---

# task/mounted-guard-clear

## Purpose
The mounted bearer's guards still put his sword into the horse or his own body in 0.7 % of the frames in which he holds one. `U-FBXKSOR4MSQDLKQC` promised that this never happens; this task mends it, whether the owner lets him into the game before or after.

## Scope
In: the turns of the right, low and left guard of `bearer_horse_sword` in `content/render/poses.json` (and its copies in `core/net/testdata/sideways/` and `dev/fit_arms/`); how a guard glides while the chest turns (`client/glide.pmr`, `client/pose.pmr`, `client/parry.pmr`); their tests.
Out: which side he rides by a man on, which is `U-44E6I6ZN3MVDYKWH` since the review; `core/battle/`; how other kinds are drawn; the bearer's own blows; how a hit or a block shows (the owner's sheet); capes in the horse's back.

## Context & constraints
- Branch `mounted-guards` in `gpc21:/scratch/agent2/horse-and-sword/mounted-guards`: the six commits of `mounted-guard-clear` that draw the guards, on main.
- Three causes, measured over 27 battles (scripts and logs in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-review3/`): a still guard where the pose blends between upright and leaning, chest at 25 to 50 degrees (right +31.25 to +34.75, 5.21 cm; low in three stretches from -25.25 to -32.75, 1.67 cm; left -33.25 to -33.75, 0.42 cm); a guard raised or changed while the chest swings at 200 to 800 degrees a second (17 cm); a guard out at a blow or on its way back (12.9 cm).


## Next
Hold: Waits for the owner's word on the skips of the new guard: drive-calls/2026-12-31-guard-and-crowd, question guard-jump

Reviewed and through every gate (`490d9054`). Before it lands: the owner's word on drive-calls/2026-12-31-guard-and-crowd (`guard-jump`), which also covers the two criteria that are not met to the letter, how deep the mail may lie in his coat and the cost of an unmet slash.

## Evidence
- `mounted-guards` (the guards of `74db5082` on main), as its author and an independent reviewer measured them, with the same figures, 2026-12-31. In the 27 recorded battles nothing of sword, arm or hand is inside horse, pole or body in any of 23,896 frames with a guard up (177 before, 17.0 cm at worst). Of 4,032 guards taken in still poses up to 0.55 s after his own blow, 206 have something inside (1,295 before), 17.5 cm at worst (19.0 before), all of them within 0.28 s of the blow; none of the 55 such guards in the battles has.
- Parry 72/75 and 73/75. 76 of 77 kinds are drawn as before.
- Not met to the letter: the forearm's mail is deeper than 2 cm in his own coat in 39 frames, 2.47 cm at worst (11.4 before); the criterion says 0.5.
- Not met to the letter: an unmet slash costs 5.40 to 5.59 ms in all on deb38, where the criterion says 5.3 and main takes 5.51 to 5.65 on the same host. A met one costs 2.54 to 2.62 (main 2.09 to 2.17), and the dearest frame in which a guard is taken 0.43 ms (main 0.009); 20 bearers who all take a guard in one frame cost 0.57 to 1.25 ms.
- A hurried guard jumps in one frame: 67 frames in the 27 battles (101 before the fix round), the sword's point by 9 cm in the middle case and 83 at most.
- `490d9054` (2026-12-31): `mise run check` "passed, and may go to main"; pomar check for linux, macos and windows, fmt, line starts, reuse, dp check, `net:hash`, `save:resume` and the smoke on deb19 all exit 0.
- Frame gate at `490d9054` on deb19: all three scenes within; p50 / p99 of a frame 2.81 / 4.77 ms (tiered), 8.30 / 14.04 (follow), 9.31 / 14.34 (crush), limits 16.67 / 33.30. The records ride into `bench/results/gate.jsonl` with the next code branch.

## Harvest
- [ ] backlog: A guard the mounted bearer takes within 0.28 s of his own blow can go up to 17.5 cm through his neck or body in a still pose, as on main; the worst is a chop into the low guard. No battle showed it. A test there asks only that a third of the slashes is met (`client/pose_test.pmr`), and no test notices that `stands.share` is not put back when a hurry is undone.
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
