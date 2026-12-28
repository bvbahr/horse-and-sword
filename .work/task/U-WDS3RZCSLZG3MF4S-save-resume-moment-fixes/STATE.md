---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - save-resume --save-at 2455 --threads 4 passes with 100% tick digest parity and byte-identical final save
  - save-resume --save-at 1800 passes cleanly without panicking on giving seat, and default --fell-at tracks --save-at cleanly (preserving 2380 for default save-at 2415) with clear validation for incompatible explicit --fell-at
  - mise run save:resume and mise run check pass
---

# task/save-resume-moment-fixes

## Purpose
Fix false save-resume divergence and giving-seat timing panics in `bench/save-resume/main.pmr` when saving at non-default ticks (such as `--save-at 2455 --threads 4` and `--save-at 1800`), unblocking reliable save-resume gate verification for `slice/s-m2-gates` (`U-4MLO2YODSWDTYEVM`).

## Scope
In: Rebuild the unsaved spatial grid before bot `command()` runs in `play_tick` (`bench/save-resume/main.pmr`), make default `--fell-at` track `--save-at` cleanly while preserving `2380` for default `--save-at 2415`, validate incompatible explicit `--fell-at` vs `--save-at` combinations cleanly, and verify with direct runs plus `mise run save:resume` and `mise run check`.
Out: Any change to battle simulation determinism, wire format, or save format/version.

## Context & constraints
- Support slot explicitly unblocking `slice/s-m2-gates` (`U-4MLO2YODSWDTYEVM`).
- Reference prior fix on `contact-hits-trial` (`79c0701`: `sim::build_grid(&mut played.host.w)` at the start of `play_tick`), checking there is zero side effect on `admit` vs `advance_by`.
- Must preserve `mise run save:resume` defaults (`--save-at 2415`, effective `fell_at = 2380`) and satisfy `L-WOHG5J7H6X2YY4HE`, `L-5VE4ZPVFYXVXSS47`, `L-AOBREV25DRYFVOUZ`.

### Origin
Promoted from backlog: B-D7XCGLKQAB6XYGQB The resume check fails for some moments of saving, by its own players

### Why
The check that a resumed battle goes on alike fails for some moments of saving on main: at tick 2456 with `--save-at 2455 --threads 4`, seen on 2026-12-26 at 2e3f76a. The battle is not at fault. The check's own players look for their foes in the grid, which still holds who fell in the last tick, and a grid is not saved. Whoever saves at another moment than the check does today goes looking for a fault that is not there.

### Done-when
- `save-resume --save-at 2455 --threads 4` passes

### Notes
- The contact trial has the cure: build the grid before the players choose (`play_tick`, branch contact-hits-trial, 79c0701).
- Saving at tick 1800 ends in a panic of the check, "the giving seat holds no soldier to give up".


## Next
Finalize, close, push to origin/main, and remove the `save-resume-moment-fixes` worktree and branch.

## Evidence
- Branch commit `f6ac383` merged `--no-ff` into `main` at `9761f4b` after independent `astra` Round 1 review returned `APPROVE` (0 High, 0 Medium, 1 out-of-scope Low note on pre-existing living-replacement assumption filtered out).
- Post-merge `mise run check` PASS on `9761f4b` (`check:records` ok, `check:static` + all unit tests including 4 new `bench/save-resume/main_test.pmr` tests wired into `mise-tasks/check/static`).
- Post-merge `mise run save:resume` PASS (`25.95s`): all 4 shipped scenarios (`coop` 1t/4t tick 2415 -> 300/300 ticks, `5075536` bytes; `four_tiers` 4t `--bearer-falls --fell-at 0` -> 300/300 ticks, `1127946` bytes; `coop_adaptive` 4t tick 900 -> 300/300 ticks, `3288500` bytes).
- Post-merge direct acceptance runs on merged release binary (`9761f4b`):
  - `--save-at 2455 --threads 4`: 300/300 ticks match, tick 2755 saves byte-identical (`5075604` bytes, final digest `0xd18d01df9ab27b52`).
  - `--save-at 1800 --threads 4`: 300/300 ticks match, tick 2100 saves byte-identical (`5075556` bytes, final digest `0xab5596ea05e45d21`), zero giving-seat panic.
- Coder matrix additionally verified `--save-at 2455 --fell-at 2380`, `--save-at 1800 --threads 1` (identical digest to 4t), `--save-at 1800 --fell-at 0`, `--save-at 200`, `--save-at 141 --fell-at 141`, `--save-at 100` (clean auto-skip), and fast `exit=1` validation errors for `--save-at 1800 --fell-at 2380`, `--fell-at 140`, `--hosting four_tiers --fell-at 500`, and `--fell-at -2`.

## Harvest
- [x] learning: recorded `L-5AXQQ7XJNBCBYZL5` (synthetic kills outside `sim::resolve` must clear dead combat state and AI cocks before saving)
- [x] learning: unsaved spatial grid rebuild before bot queries already covered by `L-WOHG5J7H6X2YY4HE`
- [x] backlog: `astra` Low note on pre-existing replacement-availability assumption in `bench/save-resume/main.pmr:336-343` filtered out (no concrete cost on current hostings)
