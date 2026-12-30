---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/glide.pmr smooths discrete rest-state trunk_yaw jumps (+45->-45, shortest-arc wrap +170->-170 including under an 80 ms frame hitch, +45->0, 0->+45) without snap, while keeping continuous 180 deg/s turning lag-free across 20/30/60 FPS (including during an 80 ms hitch and turn reversals) via velocity-predicted jump detection min(|wrap(safe-was)|, |wrap(safe-pred)|) > threshold
  - Combat landing pose exactness (wound == 1.0, first-observed landings, Stop(at=1.0), early-stopped sync) and bounded glide shift culling soundness (<= 2*pose_shift_most, <= kind_reach) hold with 0 regressions across all lean & non-lean rigs
  - Unit and integration regressions in client/glide_test.pmr and client/pose_test.pmr explicitly cover the 80 ms +170->-170 wrap hitch, +45->-45/0/+45 rest jumps, 20/30/60 FPS continuous 180 deg/s turning (steady, 80 ms hitch, and reversal), and combat-landing yaw jumps
  - Zero content/ or core/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-rest-yaw-glide

## Purpose
Smooth discrete rest-state `trunk_yaw` jumps (including shortest-arc `+170° -> -170°` under an 80 ms frame hitch) in `client/glide.pmr` without lagging continuous `180 deg/s` rider torso turning across 20/30/60 FPS, using velocity-predicted jump detection rather than a brittle `dt_s`-scaled velocity cap.

## Scope
In: `client/glide.pmr`, `client/glide_test.pmr`, and rest-yaw integration checks in `client/pose_test.pmr`.
Out: `trunk_yaw` plumbing, `apply_lean`, `Track.rig` resets, and combat-landing clearance (`U-J7OXDCCCCLESUOEM`, `task/rig-lean-pose-and-wiring`); `content/` or `core/` edits.

## Context & constraints
- Split from `U-J7OXDCCCCLESUOEM` under `Reviews end` after `astra` Verification Pass 1 showed a `max(0.15, 5.0 * dt_s)` scalar threshold exceeds a 20° (`0.349 rad`) discrete wrap jump on an 80 ms frame hitch (`0.4 rad`).
- Design: track `yaw_vel: f32` on `Glide` (updated on non-jump rest frames with `dt_s > 0`, cleared on jumps/combat/`FRESH`), compute `pred_yaw = was_yaw + clamp(yaw_vel, -MAX_VEL, MAX_VEL) * min(dt_s, 0.1)`, and fire `yaw_jumped` at rest iff `min(|wrap(safe_yaw - was_yaw)|, |wrap(safe_yaw - pred_yaw)|) > 0.18`. This glides steady 20° wraps even on an 80 ms hitch while keeping continuous `180 deg/s` turns (steady, 80 ms hitch, and turn reversals) at 0 lag across 20/30/60 FPS.
- Depends on `U-J7OXDCCCCLESUOEM` (`task/rig-lean-pose-and-wiring`) merging to `main` first.


## Next
Implement velocity-predicted discrete rest-state `trunk_yaw` jump smoothing and regressions in worktree `/scratch/agent1/horse-and-sword/rig-lean-rest-yaw-glide`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
