---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Every server started by mise run smoke and dev/smoke-resume.sh binds an ephemeral port (--port 0) and isolates XDG_STATE_HOME, key files, and temporary outputs per part under $HAS_OUT
  - mise run smoke runs all 10 existing smoke parts (including dev/smoke-resume.sh) in parallel through dev/smoke_run.py in under 90 s on quiet gpc21, preserving every assertion, exact failure exit codes (including exit 1 for render_gate_melee and render_gate_strike client failures), shellcheck/REUSE cleanliness, and zero orphaned process groups on exit, failure, or INT/TERM
---

# task/smoke-wire-parallel

## Purpose
Wire `dev/smoke_run.py` into `dev/smoke-resume.sh` and `mise-tasks/smoke` with ephemeral server ports (`--port 0`), per-part `$HAS_OUT`/`XDG_STATE_HOME`/key/log isolation, all 10 existing smoke checks, exact failure exit codes, and verified quiet-host `< 90 s` completion on `gpc21` per `D-I6WPQ446W2MWBGAS`. Second vertical child of `slice/s-parallel-smoke-runs` (depends on `U-AUGHHFAHSAW4XF5H`).

## Scope
In:
- `dev/smoke-resume.sh`: per-run `$HAS_OUT` isolation (`SMOKE_RESUME_DIR` / `mktemp -d`), isolated `XDG_STATE_HOME`, ephemeral `--port 0`, `python3 dev/smoke_run.py xvfb`, and clean process-group teardown.
- `mise-tasks/smoke`: dispatch all 10 existing parts (including `dev/smoke-resume.sh`) longest-first through `dev/smoke_run.py` with `--port 0`, per-part isolated `XDG_STATE_HOME`/keys/logs under `$HAS_OUT`, `SMOKE_JOBS` / `LP_NUM_THREADS` physical-core capping, and exact original failure exit codes (including exit `1` for `render_gate_melee`/`render_gate_strike` client failures).
- `dev/smoke_run_test.py`: add CLI option/argument validation test for `mise-tasks/smoke` (exit `2`, no side effects).
Out: Any `.pmr`, `.c`, `.json`, or `.work/` edits; weakening or removing any existing smoke scenario or assertion.

## Context & constraints
- Third vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) and `U-FJT2QNGAJPZDYO62` (`task/smoke-run-cli`) to merge onto `main`.
- Quiet-host `< 90 s` acceptance gate on `gpc21` must be measured empirically when `gpc21` is quiet (no extrapolating from loaded-host runs).
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency (`debian:trixie-slim` CI).

## Next
Wait for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) and `U-FJT2QNGAJPZDYO62` (`task/smoke-run-cli`) to merge onto `main`, then branch and wire `dev/smoke_run.py` into `dev/smoke-resume.sh` and `mise-tasks/smoke` and verify the quiet-host `< 90 s` gate.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
