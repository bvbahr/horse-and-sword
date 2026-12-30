---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - core/shapes/poses.pmr adds optional declarative Rig.pin (upper, lower, hand_m) with strict load-time validation (child chain parent->upper->lower, unused by poses/weapon/shield/parry/leans/children, non-degenerate rest bend triangle, like/without inheritance parity) and a shared deterministic trig-free analytical 2-bone IK solver poses::solve_pin producing exact orthonormal frames with <= 1e-5 m rest-pose identity and <= 1e-5 m shoulder/elbow/hand-pin accuracy within reach and clamped finite output beyond reach
  - core/battle/forms.pmr#frames_of and client/pose.pmr both invoke poses::solve_pin for rigs with pin (with client/pose.pmr matching forms.pmr to <= 0.1 mm same-origin across trunk_yaw and lean sweeps, keeping culling reach_of sound, and keeping idle/glide/rear/death continuity smooth); dev/fit_arms/{emit,check}.pmr preserve and verify Rig.pin with full like/without parity matching leans
  - Dedicated unit tests in core/shapes/poses_test.pmr, core/battle/forms_test.pmr, client/pose_test.pmr, and dev/fit_arms/{emit_test,check_test}.pmr prove schema validation, like/without inheritance, rest identity, 2-bone IK accuracy/clamping, same-origin client-vs-forms agreement, and fit_arms emit/check parity; zero content/ or sim/wire/save edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/rig-limb-pin

## Purpose
Add declarative 2-bone limb pinning (`Rig.pin`) and a shared deterministic trig-free 2-bone IK solver (`poses::solve_pin`) across `core/shapes/poses.pmr`, `core/battle/forms.pmr`, `client/pose.pmr`, and `dev/fit_arms/{emit,check}.pmr` so a moving trunk keeps a pinned off-arm attached at both shoulder and fixed saddle grip.

## Scope
In: `core/shapes/poses.pmr`, `core/shapes/poses_test.pmr`, `core/battle/forms.pmr`, `core/battle/forms_test.pmr`, `client/pose.pmr`, `client/pose_test.pmr`, `dev/fit_arms/{emit,check,emit_test,check_test}.pmr` (plus `dev/fit_arms/fitter_test.pmr` only if a struct literal constructs `poses::Rig` directly).
Out: `content/` JSON edits (wired next in `U-FBXKSOR4MSQDLKQC` `task/mounted-bearer-sword` Fix Round 1), `core/battle/{sim,melee,strikes,world,runner,session}.pmr`, wire/save formats, and `client/{battle_view,served,observer}.pmr` (Slot 1).

## Context & constraints
- Prerequisite mechanism for `U-FBXKSOR4MSQDLKQC` (`task/mounted-bearer-sword`) Fix Round 1 after `astra` Round 1 (`%260`) surfaced Medium 2: unparented `off_arm`/`off_forearm` detached up to 50.0 cm from the rotated/leaned `trunk` shoulder while keeping the banner pole fixed on the saddle.
- `Rig.pin` declares `{ "upper": "<limb>", "lower": "<limb>", "hand_m": [x, y, z] }`. The rest bend plane is derived uniquely at load time from non-collinear `(limbs[upper].joint, limbs[lower].joint, hand_m)` so rest-pose identity (`parent == I => upper == I, lower == I`) holds by algebraic construction.
- `poses::solve_pin` uses orthonormal rest-to-posed triad mapping (zero trig: only `sqrt`, dot, cross, add, mul) and clamps target distance safely into `[|L1 - L2| + eps, L1 + L2 - eps]` (handling collinearity with deterministic fallback) so `NaN`/non-finite output is impossible.
- Both `core/battle/forms.pmr#frames_of` and `client/pose.pmr` call the exact same `poses::solve_pin` in upright-local space so same-origin agreement holds to `<= 0.1 mm` across `trunk_yaw` and lean sweeps, while `client/pose.pmr` keeps `reach_of` culling sound and `glide`/idle/rearing/`stand_again` smooth.
- Zero shipped content uses `"pin"` in this task, so `net:hash` stays bit-identical (`0x34a5b8fbf1cdd8de`).


## Next
Implement `Rig.pin`, `poses::solve_pin`, `forms.pmr`/`pose.pmr` integration, `dev/fit_arms/{emit,check}.pmr` parity, and unit tests in worktree `/scratch/agent1/horse-and-sword/rig-limb-pin`, run independent `astra` review, and land via `mise run land` to unblock `U-FBXKSOR4MSQDLKQC` Fix Round 1.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
