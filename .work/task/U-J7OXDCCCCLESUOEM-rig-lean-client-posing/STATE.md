---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - client/{battle_view,poses,glide,pose,served,observer}.pmr plumb rider-vs-horse trunk_yaw (exact for local mounted player and observer; 0.0 default for remote agents, zero wire change), scale the lean limb by lean_share with outer R_y(trunk_yaw) rotation (including rot_y(trunk_yaw, scaled.shift)), normalize non-finite trunk_yaw (NaN/+Inf/-Inf) to 0.0, preserve the non-leaning fast path (L-5REH3S6WUC66HPSC) and culling reach_of soundness (D-T35VGH4NM46SFMPL, bounding active lean-limb glide shifts <= 2*pose_shift_most so drawn <= shift_most = 3*M unconditionally)
  - Discrete rest-state trunk_yaw jumps (+45->-45, wrap +170->-170, +45->0, 0->+45) and rest_within_m crossings turn smoothly without snap while preserving lag-free continuous turning AND strict combat landing pose exactness (yaw jumps during combat or on the final landing frame wound == 1.0 never leave a residual offset on the landing pose)
  - Unit and proof tests in client/{poses,glide,pose,served,observer}_test.pmr verify lean_share/apply_lean rotation + non-finite yaw safety, same-origin client-vs-forms agreement <= 5.0 mm on non-leaning poses plus explicitly labelled pivot-relative full-lean agreement <= 5.0 mm (zero multi-pose target stitching, asserting the exact 84.5 mm same-origin seat-lever offset without forbidding leaning rigs in shipped content), world-space rearing + full lean trunk orientation <= 1.0 deg (both yaw signs, cp=1.0 and cp=0.78, zero double-pitching, unrotated banner), live-to-corpse death continuity <= 5.0 mm mid-lean, snap-free discrete rest-yaw + combat-landing yaw-jump exactness, and adversarial zero-slack bounded-glide culling <= kind_reach
  - Zero content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-client-posing

## Purpose
Add pure `client/` mounted `trunk_yaw` and rig-lean posing runtime (scaled lean + outer `R_y(trunk_yaw)`, bounded glide shifts, snap-free discrete rest-yaw smoothing with exact combat landing alignment, and full geometric/rearing/culling/death proofs) on top of `U-4PX45GLCMIPB7ZS5` (`task/rig-lean-schema-and-forms`), with zero `content/` or wire edits.

## Scope
In: `client/{battle_view,poses,glide,pose,served,observer,stub}.pmr` and client unit/proof tests (`client/{poses,glide,pose,served,observer,blood,camera,scenario,stops,tier_hold}_test.pmr`).
Out: `core/` schema/forms & `dev/fit_arms` (handled by `U-4PX45GLCMIPB7ZS5`); any edits under `content/` (deferred to Task B `task/mounted-bearer-sword`); net snapshot wire replication of remote mounted `trunk_yaw` (0.0 default here); 2-DOF horse-heading + rider-yaw `forms.pmr`/`contact.pmr` origin alignment (deferred to `5m` `slice/s-contact-hits`).

## Context & constraints
- Split from `U-4PX45GLCMIPB7ZS5` under `Reviews end` after `astra` Verification Pass 1 resolved all 6 Round 1 findings (`H1/H2/M1/M2/L1/L2`) and surfaced two regressions in `client/glide.pmr` (N1: `yaw_jumped` firing during combat bypassed `strike_to_go` on landing blows) and `client/pose_test.pmr` (N2: `lean_poses_checked == 0` forbade Task B leaning content).
- Reference branch `rig-lean-mechanism` (`d50b0bea`) holds the verified baseline for all 6 Round 1 fixes; this task starts cleanly after `U-4PX45GLCMIPB7ZS5` merges to `main`, fixing N1 (restrict `yaw_jumped` to `not fight_moving` + regression asserting exact landing pose when yaw jumps on `wound == 1.0`) and N2 (remove `lean_poses_checked == 0`, asserting bounds conditionally).
- Design report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md`.
- `L-5REH3S6WUC66HPSC`, `D-T35VGH4NM46SFMPL`, `D-ENMXGY6ZVKDLQPSP`, `D-IXVTAKKSGLMVXCRF`.

## Next
Starts immediately after `U-4PX45GLCMIPB7ZS5` (`task/rig-lean-schema-and-forms`) merges onto `main`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
- [ ] backlog: Mounted 2-DOF contact origin alignment for `slice/s-contact-hits` (`5m`) — `seat.z = -0.1 m` shifts rider waist pivot by `||(R_y(horse_heading) - R_y(face)) * (seat + lean.joint)||` (`84.5 mm` at `50°`, `~100 mm` at `60°`) relative to 1-DOF single-heading `forms.pmr`
- [ ] learning: `stand_again` must restore `last.trunk_yaw = tracks[index].glide.trunk_yaw` because `served.pmr` and `observer.pmr` emit `0.0` for dead agents
- [ ] learning: Keeping `off.turn.shift` frame-consistent via `rotate_y(safe_yaw - was_yaw)` only when `begun == none` plus clamping `off.turn.shift` to `2 * pose_shift_most` in `begun` keeps `||drawn.shift|| <= 3M == shift_most` unconditionally without breaking combat landing deadlines (`yaw_jumped` restricted to rest)
