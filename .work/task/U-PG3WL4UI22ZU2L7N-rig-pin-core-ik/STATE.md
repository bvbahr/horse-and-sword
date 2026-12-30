---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - core/shapes/poses.pmr adds optional declarative Rig.pin (upper, lower, hand_m) with strict load-time f64 validation (child chain parent->upper->lower, unused by poses/weapon/shield/parry/leans/children, non-degenerate rest bend triangle, like/without inheritance parity) and a shared deterministic trig-free f64 analytical 2-bone IK solver poses::solve_pin using Householder bisector minimum-arc parallel transport (bisector = rest_dir + span_dir, falling back only at genuinely unresolved exact antipode |bisector| <= 1e-12) with guarded f64-to-f32 conversion, producing exact orthonormal frames with <= 1e-5 m rest-pose identity, <= 1e-5 m shoulder/elbow/hand-pin accuracy within reach, continuous elbow motion across both +/-pin.pole and the former 1e-6 boundary on both sides, and clamped finite output beyond reach
  - core/battle/forms.pmr#frames_of invokes poses::solve_pin for rigs with pin; dev/fit_arms/{emit,check}.pmr preserve and verify Rig.pin with full like/without parity (including rejecting `without` dropping a kept limb's parent)
  - Dedicated unit tests in core/shapes/poses_test.pmr, core/battle/forms_test.pmr, and dev/fit_arms/{emit_test,check_test}.pmr prove schema validation, like/without inheritance and dropped-parent rejection, rest identity on shallow translated triangles, Householder parallel-transport continuity across +/-pin.pole and both sides of the former 1e-6 boundary, antipode fallback tiers, f64->f32 overflow guards, 2-bone IK accuracy/clamping, and fit_arms emit/check parity; zero client/pose.pmr, content/, or sim/wire/save edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume 4/4 all pass
---

# task/rig-pin-core-ik

## Purpose
Add declarative 2-bone limb pinning (`Rig.pin`) and the shared deterministic trig-free `f64` Householder-transport 2-bone IK solver (`poses::solve_pin`) across `core/shapes/poses.pmr`, `core/battle/forms.pmr`, and `dev/fit_arms/{emit,check}.pmr` so `task/rig-pin-client-pose` (`U-PZ6DURQNNM7BT3CU`) can wire client posing cleanly on top.

## Scope
In: `core/shapes/poses.pmr`, `core/shapes/poses_test.pmr`, `core/battle/forms.pmr`, `core/battle/forms_test.pmr`, `dev/fit_arms/{emit,check,emit_test,check_test,fitter_test,fk_test,spec_test}.pmr`, and mechanical `pin = none` struct-literal update in `client/glide_test.pmr`.
Out: `client/pose.pmr` and `client/pose_test.pmr` (split into sibling `U-PZ6DURQNNM7BT3CU` `task/rig-pin-client-pose`), `content/` JSON edits (wired in `U-FBXKSOR4MSQDLKQC` `task/mounted-bearer-sword` Fix Round 1), `core/battle/{sim,melee,strikes,world,runner,session}.pmr`, wire/save formats, and `client/{battle_view,served,observer}.pmr` (Slot 1).

## Context & constraints
- Split under `Reviews end` after `astra` Verification Pass 1 (`5431ed60`, preserved read-only on branch `rig-limb-pin`) confirmed H1 (`client/pose.pmr`), M1 (`f64` rest basis + overflow guards), and M2 (`emit.pmr` dropped parent) RESOLVED (`0H/0M/0L` across `forms.pmr`, `emit.pmr`, `check.pmr`, `client/pose.pmr`), leaving only one Medium in `core/shapes/poses.pmr:416-424`: `1 + cos_arc <= 1e-6` created a finite-width (`~0.56 mm`) discontinuity boundary around the antipode (`400 mm` elbow flip for `0.01 mm` shoulder move from `(0.8,-0.00056,0)` to `(0.8,-0.00057,0)`).
- Replacing `1 + cos_arc` division with the algebraically identical Householder bisector reflection `bisector = rest_dir64 + span_dir`, `half = bisector / |bisector|`, `pole_raw = pole64 - 2 * dot(half, pole64) * half` preserves linear `f64` precision down to `|bisector| > 1e-12` (`~4e-13 m` on a `0.4 m` arm — five orders of magnitude smaller than 1 `f32` ULP), confining the deterministic fallback strictly to genuinely unresolved exact `180°` antipodes (`|bisector| <= 1e-12`).
- Zero shipped content uses `"pin"` in this task, so `net:hash` stays bit-identical (`0x34a5b8fbf1cdd8de`).

## Next
Create worktree `/scratch/agent1/horse-and-sword/rig-pin-core-ik` off `origin/main`, bind `U-PG3WL4UI22ZU2L7N`, implement the clean core/forms/fit_arms slice with the `f64` Householder bisector transport + continuity proof, pass independent `astra` review, and land via `mise run land` to unblock `U-PZ6DURQNNM7BT3CU`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
