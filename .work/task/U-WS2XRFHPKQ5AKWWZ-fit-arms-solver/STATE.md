---
phase: finalize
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
All criteria verified on `main` (`963fd4e0`); ready to finalize, harvest learning, and close `U-WS2XRFHPKQ5AKWWZ`.

## Evidence
- Commits `8d46ffe1`, `d9899fd0`, and `abc17fbd` merged `--no-ff` onto `main` at `963fd4e0` (`dev/fit_arms/fitter.pmr` 1,865 lines + `dev/fit_arms/fitter_test.pmr` 3,101 lines; zero `client/` imports, zero changes to shipped `content/` JSON):
  - Zero-turn identity (`0.00 cm`, exact `==` across all 6 `Turn64` components including sub-tenth/sub-mm precision and `±360.0°` both-signs loader round-trip + out-of-range rejection).
  - Full-turn convergence across all four rig families (`sword`, `bare_sword`, `spear`, `lance`) on top of aimed poses (`31ecef67`) with distal metal-point weapon tips, rotated orthonormal shield tangent clearance, lossless pose-locality Jacobian caching, and $C^1$ `strike_excursion_barrier` (dropping `sword`/`bare_sword.chop` `strike_max_cm` from `2.604 cm` to `1.706 cm`, worst shipped rig `1.836 cm`, all guards `0.04–0.19 cm`).
  - Fail-closed `OutHierarchy` partial-refit parent-frame checks, up-front input turn validation, and `validate_chain_root_parent` rejecting non-body chain-root parents, body limbs inside arm chains, and overlapping weapon/shield chains.
- Independent `astra` reviews:
  - `%104` Verification Pass 1 (`.8.md`): **APPROVE** on `5b8da098` (rebased `d9899fd0`; 0 High, 0 Medium; 1 Low quoted `'arm'` nit folded into `abc17fbd`).
  - `%112` (`.5.md`): **APPROVE** on rebase integration commit `abc17fbd` (0 High, 0 Medium, 1 non-blocking Low non-strike barrier slot test suggestion).
- All post-merge gates passed on `main` (`963fd4e0`):
  - Cross-OS `pomar check . --os linux/macos/windows --deny-warnings`: 0 warnings (268.5 / 249.2 / 242.4 ms)
  - `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check`: all pass
  - Debug `pomar test dev -v --deny-warnings`: `40 passed, 0 failed` (slowest `test_fit_sword_told_cut_blows` `2.203 s <= 3.0 s`)
  - `mise run check`: pass in `175.31 s` (`40/40` `dev` tests green alongside all other packages)

## Harvest
- [x] learning: pair pure $L_2$ trajectory fitting with a $C^1$ quadratic-to-linear strike-excursion barrier so pose regularization cannot leave isolated strike-endpoint outliers above the $L_\infty$ drift bound (recorded in closing commit)
