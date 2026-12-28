---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/fit_arms/{emit,check,main}.pmr emit valid poses.json and bodies.json (with detached like-rigs, symmetric waist_y torso/hips reclassification, in-memory pre-write preparation, and symlink-before-dotdot canonical output-path collision rejection) and verify all drift/semantic/body-assignment invariants
  - Automated tests in dev/fit_arms/ prove zero-turn identity, full-turn convergence across all 4 rig families, all drift-check tamper cases, combined symlink+dotdot path collision refusal, and every individual debug test finishes well under 10s
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, pomar build dev/fit_arms, and mise run check all pass with zero changes to shipped content JSON or battle verdicts
---

# task/fit-arms-cli-and-checker

## Purpose
Layer the JSON emitter, drift checker, and fit-arms CLI cleanly on top of `task/fit-arms-foundation` (`U-P4MSIZDI7FMGO55K`) and `task/fit-arms-solver` (`U-WS2XRFHPKQ5AKWWZ`), with symlink-before-dotdot output path collision safety, zero-turn precision preservation on emit, and comprehensive tamper/CLI integration tests.

## Scope
In:
- `dev/fit_arms/{emit,check,main}.pmr` and integration tests (`fit_arms_test.pmr`) layered on top of `U-P4MSIZDI7FMGO55K` (`task/fit-arms-foundation`) and `U-WS2XRFHPKQ5AKWWZ` (`task/fit-arms-solver`):
  - JSON emitters for `poses.json` (detached non-turning `"like"` rigs such as `bearer_sword`/`bearer_lance`, plus exact unrounded precision preservation for untouched zero-turn rows) and `bodies.json` (symmetric `waist_y` torso/hips/skirt/cape tagging).
  - Pre-write in-memory preparation of both outputs and true symlink-before-`..` component-wise canonical path collision detection for `--write-poses` / `--write-bodies` (catching `/work/link/../out.json` vs `/data/out.json` where `link -> /data/subdir`).
  - Drift checker (`check.pmr`) verifying `melee.json` timing parity, trajectory strike/landing/overall position & flat drift, guard/parry/`strike_least` semantics, missing/reassigned non-chain limbs, per-body landmarks & torso/skirt tags across all bodies of a rig, and conflicting `--spec`/`--rig` filter rejection.
  - `fit-arms` CLI (`fit` and `check`) + fast debug-mode integration tests (`<= 3 s` each).
Out: Foundation and solver modules (`U-P4MSIZDI7FMGO55K`, `U-WS2XRFHPKQ5AKWWZ`), editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Final vertical child of the split from `body-turns-arm-fitter` (`61f22dfc`); waits for siblings `U-P4MSIZDI7FMGO55K` (`task/fit-arms-foundation`) and `U-WS2XRFHPKQ5AKWWZ` (`task/fit-arms-solver`) to merge onto `main`.
- Specifically addresses `astra` Verification Pass 1 Finding #8 (`emit.pmr:35-36,55-64`: resolve symlinks component-by-component BEFORE collapsing subsequent `..` components, instead of calling `os::abs_path` first) and zero-turn precision preservation on emit.

## Next
Waiting for siblings `U-P4MSIZDI7FMGO55K` (`task/fit-arms-foundation`) and `U-WS2XRFHPKQ5AKWWZ` (`task/fit-arms-solver`) to merge onto `main`, then branch `fit-arms-cli-and-checker` off `main`, port `emit`/`check`/`main` + integration tests from `61f22dfc` with true symlink-before-`..` canonicalization and zero-turn emit precision preservation + regression tests, verify all gates, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
