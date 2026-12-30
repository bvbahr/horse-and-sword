---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/glide.pmr smooths discrete rest-state trunk_yaw jumps (+45->-45, shortest-arc wrap +170->-170 including under an 80 ms frame hitch from rest or immediately following a 180 deg/s turn in either direction, +45->0, 0->+45) without snap, while keeping continuous 180 deg/s turning lag-free across 20/30/60 FPS (including during an 80 ms hitch and a +180->-180 deg/s turn reversal on the hitch frame itself) via bounded-speed jump detection |wrap(safe-was)| > clamp(3.5 * max(dt_s, 0.0), 0.18, 0.30)
  - Combat landing pose exactness (wound == 1.0, first-observed landings, Stop(at=1.0), early-stopped sync) and bounded glide shift culling soundness (<= 2*pose_shift_most, <= kind_reach) hold with 0 regressions across all lean & non-lean rigs
  - Unit and integration regressions in client/glide_test.pmr and client/pose_test.pmr explicitly cover the 80 ms +170->-170 wrap hitch (from rest and after +180/-180 deg/s moving samples), +45->-45/0/+45 rest jumps, 20/30/60 FPS continuous 180 deg/s turning (steady, 80 ms hitch, and reversal on the hitch frame itself), and combat-landing yaw jumps
  - Zero content/ or core/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-rest-yaw-glide

## Purpose
Smooth discrete rest-state `trunk_yaw` jumps (including shortest-arc `+170° -> -170°` under an 80 ms frame hitch) in `client/glide.pmr` without lagging continuous `180 deg/s` rider torso turning across 20/30/60 FPS, using a bounded-speed jump threshold rather than an uncapped `dt_s` cap or fragile velocity prediction.

## Scope
In: `client/glide.pmr`, `client/glide_test.pmr`, and rest-yaw integration checks in `client/pose_test.pmr`.
Out: `trunk_yaw` plumbing, `apply_lean`, `Track.rig` resets, and combat-landing clearance (`U-J7OXDCCCCLESUOEM`, `task/rig-lean-pose-and-wiring`); `content/` or `core/` edits.

## Context & constraints
- Split from `U-J7OXDCCCCLESUOEM` under `Reviews end` after `astra` Verification Pass 1 showed an uncapped `max(0.15, 5.0 * dt_s)` threshold exceeds a 20° (`0.349 rad`) discrete wrap jump on an 80 ms frame hitch (`0.4 rad`).
- Design (reconciled after `astra` Review Pass 1 on `c61e18ae` proved velocity prediction fails both an 80 ms hitch coinciding with a `+180->-180 deg/s` reversal and a moving->discrete `+170->-170 deg` wrap on an 80 ms hitch): keep `Glide` stateless (no `yaw_vel` field) and fire `yaw_jumped` at rest iff `|wrap(safe_yaw - was_yaw)| > clamp(3.5 * max(dt_s, 0.0), 0.18, 0.30)`. At `20/30/60 FPS` (`dt <= 0.05 s`), `limit = 0.18 rad (10.31 deg)` keeps `180 deg/s` (`<= 9.0 deg`) lag-free; on an `80 ms` hitch, `limit = 0.28 rad (16.04 deg)` keeps `180 deg/s` (`14.4 deg`, steady, starting from still, or reversing `+180->-180 deg/s` on the hitch frame) lag-free while gliding `20.0 deg` (`0.349 rad`) wraps whether from rest or after moving in either direction; for any longer hitch `< glide_s`, `limit` caps at `0.30 rad (17.19 deg) < 20.0 deg`.
- Depends on `U-J7OXDCCCCLESUOEM` (`task/rig-lean-pose-and-wiring`) merging to `main` first.


## Next
Fix Round 1 (`rig-lean-rest-yaw-glide-fix1`) in `/scratch/agent1/horse-and-sword/rig-lean-rest-yaw-glide` addressing `astra` findings (HIGH #1 reversal on 80 ms hitch, MEDIUM #2 moving->discrete wrap on 80 ms hitch) via bounded-speed threshold, then `astra` Verification Pass 1.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
