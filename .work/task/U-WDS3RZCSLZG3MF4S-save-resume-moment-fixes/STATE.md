---
phase: execute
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
Dispatch neon-xhigh coder in worktree `/scratch/agent1/horse-and-sword/save-resume-moment-fixes` to fix `bench/save-resume/main.pmr`, verify `--save-at 2455 --threads 4`, `--save-at 1800`, and `mise run save:resume`, then run independent `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
