---
phase: finalize
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Pure Pomar library foundation under dev/fit_arms/ (math3, fk, lm, spec) built directly on core/shapes/{bodies,poses}, core/battle/melee, and std/* (zero client/ or Python/SciPy dependencies) implements exact FK matching core/shapes/poses and client/pose, canonical +/-360.0 deg f32-radian round-trip conversion matching core/shapes/poses.pmr#Turn.read without relaxing out-of-range bounds, a deterministic LM nonlinear least-squares solver with honest evaluation accounting and nonfinite Jacobian/trial handling, and strict turn-spec parsing/validation (absolute 17 deg hip yaw cap, core/shapes/poses schema bounds, and branching-carrier two-handed parry detection via poses::carries_branch)
  - Automated unit tests under dev/fit_arms/ (fk_test, lm_test, spec_test) prove exact distal metal-point weapon tip coordinates across sword, spear, bare_sword, and lance rigs, exact +/-360.0 deg f32-radian round-trip canonicalization vs strict 1-ULP-over rejection, LM honest eval accounting and nonfinite recovery/stagnation failure, one-handed zero-yaw parry guard-turn acceptance vs two-handed branching-carrier rejection, and every individual debug test finishes well under 10 s
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check (including debug pomar test dev) all pass with zero changes to shipped content JSON or battle verdicts
---

# task/fit-arms-foundation

## Purpose
Build the pure Pomar mathematical, FK, nonlinear-solver, and turn-spec foundation under `dev/fit_arms/` (`math3`, `fk`, `lm`, `spec` + unit tests; Step 2a foundation of `slice/s-body-turns` `DESIGN.md`, M2 `PLAN.md` Step `5k`) directly on `core/shapes/{bodies,poses}`, with zero `client/` or Python/SciPy dependencies, cleanly separated from the high-level trajectory/guard fitter (`U-WS2XRFHPKQ5AKWWZ`) and JSON emitter/checker/CLI (`U-4BYBVNHTV26K64QS`).

## Scope
In:
- `dev/fit_arms/{math3,fk,lm,spec}.pmr` and unit tests (`fk_test.pmr`, `lm_test.pmr`, `spec_test.pmr`):
  - `math3.pmr`: pure f64 3D math, rotation matrices, rigid frames, decimal formatters, and exact `poses::Turn.read` `±360.0°` f32-radian boundary canonicalization (`MAX_POSE_RAD_32 = (math32::PI / 180.0) * 360.0` mapping exact `±MAX_POSE_RAD_32` to `±360.0°` while keeping any strictly larger/smaller f32 radian outside `[-360.0, 360.0]`).
  - `fk.pmr`: exact FK matching `core/shapes/poses.pmr` and `client/pose.pmr`, scanning all weapon blocks for true distal weapon tips (including +275 mm spearhead and +340 mm lance point), and chest/shield clearance penalties (including sideways rider shield).
  - `lm.pmr`: pure Pomar LM solver with honest `max_evals` accounting across all residual & FD probes, zero-parameter positive-residual evaluation, backward/small-step fallback and honest failure on unrecoverable nonfinite Jacobian probes or nonfinite trial stagnation, and sparse `[col_lo, col_hi)` normal equations.
  - `spec.pmr`: strict turn-spec parser & rig validator enforcing hard `17.0 deg` hip yaw limit, `core/shapes/poses.pmr` angle/shift bounds (`[-360, 360]` deg, `[-2, 2]` m, finiteness), unsupported blow-phase rejection, and true branching-carrier two-handed parry detection (`poses::carries_branch`, NOT `most.yaw == 0.0`).
  - Fast debug-mode unit tests (`fk_test.pmr`, `lm_test.pmr`, `spec_test.pmr`, each test `<= 3 s`).
Out: High-level arm-fitting solver (`fitter.pmr`, `fitter_test.pmr` — handled in sibling `U-WS2XRFHPKQ5AKWWZ` `task/fit-arms-solver`, including pose-locality residual caching), JSON emission/drift checker/CLI (`emit.pmr`, `check.pmr`, `main.pmr` — handled in sibling `U-4BYBVNHTV26K64QS` `task/fit-arms-cli-and-checker`). Also out: editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Architectural split of `U-P4MSIZDI7FMGO55K` after `astra` Verification Pass 1 on `fit-arms-core` (`28a5b1a5`) resolved High #1 (partial-refit pivot checks) and Medium #2 (LM nonfinite trial stagnation) and surfaced the `±360.0°` f32-radian round-trip mismatch at the `math3::Turn64.from_pose_turn` boundary (`poses::Turn.read` produces `±6.2831855` rad which converts via f64 `180/PI` to `±360.000010°`). Reference commits preserved on branch `fit-arms-core` (`28a5b1a5`) and `body-turns-arm-fitter` (`61f22dfc`).
- Must stay acyclic (`dev/fit_arms/` imports only `core/shapes/*`, `core/battle/*`, `core/content/*`, `std/*`; never `client/`), pass cross-OS `pomar check --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, and `mise run check` (`pomar test dev`).

## Next
Delivered and merged onto `main`; finalize and close `U-P4MSIZDI7FMGO55K`.

## Evidence
- Commits `f1ecf76d` + `ec064699` merged `--no-ff` onto `main`: 7 pure Pomar files under `dev/fit_arms/` (`math3`, `fk`, `lm`, `spec`, `fk_test`, `lm_test`, `spec_test`; 4,651 lines, zero edits outside `dev/fit_arms/`, zero `client/` imports).
- Independent `astra` review: Round 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-foundation-review.01MAZ280KTKDPZSR2KDNVH54VF.5.md`) confirmed `±360.0°` `rad32_to_deg64` canonicalization PASS and surfaced 2 Mediums (rotated shield tangent basis in `fk.pmr` and zero-parameter positive-residual evaluation in `lm.pmr`); Fix Round 1 (`ec064699`) resolved both with orthonormal right-handed shield tangents across all 3 thin axes and zero-parameter residual evaluation; Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-foundation-review.01MAZ280KTKDPZSR2KDNVH54VF.8.md`) returned **APPROVE** (0 High, 0 Medium, 0 Low).
- Post-merge gates on `main`: cross-OS `pomar check . --os linux/macos/windows --deny-warnings` (0 warnings, `118 ms` each), `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, and `mise run check` (`check:records` ok in `1.36 s`, `check:static` PASS in `107.30 s` including `25/25` debug `dev` tests with slowest `dev/fit_arms` test `52.8 ms` and slowest `dev` test `889.7 ms`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: exact ±360.0 deg f32-radian conversion in poses::Turn.read widens above 360.0 in f64; canonicalize only exact ±MAX_POSE_RAD_32 in math3::rad32_to_deg64 while leaving 1-ULP-over and nonfinite values un-clamped
