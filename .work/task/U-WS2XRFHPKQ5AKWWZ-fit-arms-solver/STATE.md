---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/fit_arms/fitter.pmr layered on task/fit-arms-foundation implements zero-turn identity (including exact sub-tenth/sub-mm precision and +/-360.0 deg loader-roundtrip boundary poses), full-turn convergence across sword, spear, bare_sword, and lance rigs using true distal metal-point weapon tips, and fail-closed OutHierarchy partial-refit parent-frame checks
  - dev/fit_arms/fitter_test.pmr proves zero-turn identity (including +/-360.0 deg both signs and sub-mm precision), full-turn convergence across all four rig families with independent FK verification, one-handed zero-yaw vs branching-carrier two-handed parry fitting, partial-refit pivot/reparenting guards, and every individual debug test finishes well under 10 s
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check (including debug pomar test dev) all pass with zero changes to shipped content JSON or battle verdicts
---

# task/fit-arms-solver

## Purpose
Layer the high-level trajectory and guard arm-fitting solver (`dev/fit_arms/fitter.pmr` + `fitter_test.pmr`) cleanly on top of `task/fit-arms-foundation` (`U-P4MSIZDI7FMGO55K`), proving exact zero-turn identity (including `±360.0°` loader-roundtrip boundary poses and sub-tenth/sub-mm precision), full-turn convergence across all four rig families, and fail-closed `OutHierarchy` partial-refit parent-frame checks.

## Scope
In:
- `dev/fit_arms/fitter.pmr` and `dev/fit_arms/fitter_test.pmr` layered on `U-P4MSIZDI7FMGO55K` (`task/fit-arms-foundation`):
  - Full-trajectory blow fitter (with lossless pose-locality residual caching for fast debug-mode LM evaluation) and single-moment guard fitter with `polish_rounded_guard`, distal metal-point weapon tips, and chest/shield clearance penalties (using `fk.pmr`'s rotated orthonormal shield tangent basis).
  - Exact zero-turn identity (`0.00 mm`, `0.00 deg`) preserving unrounded input `Turn64` values (including sub-tenth degrees, sub-mm shifts, and `±360.0°` poses loaded through `poses::Poses.read`).
  - Fail-closed `OutHierarchy` partial-refit checks guarding body pivot changes and limb reparenting.
  - Fast debug-mode unit tests (`<= 3 s` each) covering all four rig families (`sword`, `spear`, `bare_sword`, `lance`), `both_hands`, `±360.0°` both signs, sub-tenth/sub-mm zero-turn precision, one-handed zero-yaw vs branching-carrier two-handed parry fitting, `use_hips=false` refit, and partial-refit pivot/hierarchy guards.
Out: Foundation modules (`math3`/`fk`/`lm`/`spec` — `U-P4MSIZDI7FMGO55K`), JSON emission/drift checker/CLI (`emit`/`check`/`main` — `U-4BYBVNHTV26K64QS`), editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Second vertical layer of the split from `fit-arms-core` (`28a5b1a5`); `U-P4MSIZDI7FMGO55K` (`task/fit-arms-foundation`) is merged on `main`.
- Reference commits preserved on branch `fit-arms-core` (`28a5b1a5`), where `astra` Verification Pass 1 already verified `OutHierarchy` partial-refit pivot checks and zero-turn sub-mm preservation clean, flagging only the `±360.0°` `from_pose_turn` boundary resolved in `U-P4MSIZDI7FMGO55K`.
- Must stay acyclic (`dev/fit_arms/` never imports `client/`), pass cross-OS `pomar check --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, and `mise run check` (`pomar test dev`).

## Next
Branch `fit-arms-solver` off `main`, port `fitter.pmr` + `fitter_test.pmr` from `28a5b1a5` (retaining fitter-owned checks without duplicating `spec_test.pmr`), add `±360.0°` (both signs) zero-turn round-trip and out-of-range rejection regression tests, verify all gates, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
