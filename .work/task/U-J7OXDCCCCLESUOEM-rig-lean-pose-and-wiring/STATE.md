---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - client/{battle_view,poses,glide,pose,served,observer}.pmr plumb rider-vs-horse trunk_yaw (exact for local mounted player and observer; 0.0 default for remote agents, zero wire change), scale the lean limb by lean_share with outer R_y(trunk_yaw) rotation (including rot_y(trunk_yaw, scaled.shift)), normalize non-finite trunk_yaw (NaN/+Inf/-Inf) to 0.0, preserve the non-leaning fast path (L-5REH3S6WUC66HPSC), atomically reset Track state on rig switches (including fallen reuse), and enforce culling reach_of soundness (D-T35VGH4NM46SFMPL, bounding active lean-limb glide shifts <= 2*pose_shift_most and clearing trailing limb slots so drawn <= shift_most = 3*M unconditionally)
  - Combat landing pose exactness (first-observed unstopped and Stop(at=1.0) landings at wound == 1.0 leave 0 residual glide offset while early-stopped rebounds sync with arms and Stop(at=1.0) does not trigger spurious wind-up glides) and smooth rest_within_m idling fades hold without snap
  - Unit and proof tests in client/{poses,glide,pose,served,observer}_test.pmr verify lean_share/apply_lean rotation + non-finite yaw safety, same-origin client-vs-forms agreement <= 5.0 mm on non-leaning poses plus explicitly labelled pivot-relative full-lean agreement <= 5.0 mm (asserting explicit horse_standard 84.5 mm seat-lever offset and per-struck-form non-leaning swept-contact targets without forbidding leaning rigs in shipped content), world-space rearing + full lean trunk orientation <= 1.0 deg (both yaw signs, cp=1.0 and cp=0.78, zero double-pitching, unrotated banner), live-to-corpse death continuity <= 5.0 mm mid-lean, rig-switch culling soundness (with accurate tolerance print in pose_test.pmr), and combat-landing yaw-jump exactness
  - Zero content/ or core/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-pose-and-wiring

## Purpose
Add pure `client/` mounted `trunk_yaw` plumbing, scaled rig-lean posing with outer `R_y(trunk_yaw)`, atomic `Track.rig` resets, unconditionally bounded lean-limb glide shifts, exact combat landing clearance, and full geometric/rearing/culling/death proofs on top of `U-4PX45GLCMIPB7ZS5` (`task/rig-lean-schema-and-forms`), with zero `content/` or wire edits.

## Scope
In: `client/{battle_view,poses,glide,pose,served,observer,stub}.pmr` and client unit/proof tests (`client/{poses,glide,pose,served,observer,blood,camera,scenario,stops,tier_hold}_test.pmr`).
Out: discrete rest-state `trunk_yaw` jump detection / smoothing (`U-QXY6QBTMGTFNAXWR`, `task/rig-lean-rest-yaw-glide`); `core/` schema/forms & `dev/fit_arms` (`U-4PX45GLCMIPB7ZS5`); any edits under `content/` (Task B `task/mounted-bearer-sword`); net snapshot wire replication of remote mounted `trunk_yaw` (0.0 default here); 2-DOF horse-heading + rider-yaw `forms.pmr`/`contact.pmr` origin alignment (`5m` `slice/s-contact-hits`).

## Context & constraints
- Narrowed under `Reviews end` after `astra` Verification Pass 1 on `e2b7c1e8` (`rig-lean-client-posing`) verified `0H/0M` across all posing, wiring, `Track.rig` reset, landing exactness, rearing, death continuity, culling, and content-proof paths, leaving only 1 Medium in the discrete rest-yaw jump threshold heuristic (`client/glide.pmr:146-147`), which split cleanly into `U-QXY6QBTMGTFNAXWR` (`task/rig-lean-rest-yaw-glide`).
- Reference branch `rig-lean-client-posing` (`e2b7c1e8`) holds the verified implementation for every file in scope; this task drops `yaw_jumped` (leaving discrete rest-yaw smoothing to `U-QXY6QBTMGTFNAXWR`) and fixes the `pose_test.pmr:4657,4662` tolerance print nit.
- Design report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md`.
- `L-5REH3S6WUC66HPSC`, `D-T35VGH4NM46SFMPL`, `D-ENMXGY6ZVKDLQPSP`, `D-IXVTAKKSGLMVXCRF`.

## Next
Dispatch coder (`neon-xhigh`) in worktree `/scratch/agent1/horse-and-sword/rig-lean-pose-and-wiring` (Slot 1) to deliver the narrowed pose-and-wiring subset cleanly off `main`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
- [ ] backlog: Mounted 2-DOF contact origin alignment for `slice/s-contact-hits` (`5m`) — `seat.z = -0.1 m` shifts rider waist pivot by `||(R_y(horse_heading) - R_y(face)) * (seat + lean.joint)||` (`84.5 mm` at `50°`, `~100 mm` at `60°`) relative to 1-DOF single-heading `forms.pmr`
- [ ] learning: `stand_again` must restore `last.trunk_yaw = tracks[index].glide.trunk_yaw` because `served.pmr` and `observer.pmr` emit `0.0` for dead agents
- [ ] learning: Keeping `off.turn.shift` frame-consistent via `rotate_y(safe_yaw - was_yaw)` only when `begun == none` plus unconditionally clamping `off.turn.shift` to `2 * pose_shift_most` and clearing trailing limb slots keeps `||drawn.shift|| <= 3M == shift_most` across rig switches
- [ ] learning: `fight_poses::stopped_s(poses, fight)` returns `some(0.0)` at `wound == stop.at, struck_s == 0.0` (e.g. `Stop(at = 1.0)` on a landing frame); callers distinguishing early-stopped rebounds from exact landings must check `since_s > 0.0`
- [ ] learning: Per-slot `Track` caches (`glide`, `posed_mps`, `stopped`) must record the active `rig` and reset atomically on rig changes across standing (`stop_blows`, `pose_standing`) and fallen (`stand_again`) paths so cross-rig reuse neither leaks shift bounds nor pops corpses
