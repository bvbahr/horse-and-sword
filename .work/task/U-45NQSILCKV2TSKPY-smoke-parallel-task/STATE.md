---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - mise run smoke runs all 10 existing smoke parts (including dev/smoke-resume.sh with SMOKE_RESUME_PARENT inside its private run_dir) in parallel through dev/smoke_run.py in under 90 s on quiet gpc21
  - mise run smoke preserves every assertion, exact failure exit codes (including exit 1 for render_gate_melee and render_gate_strike client failures), strict pre-disk-write CLI/SMOKE_JOBS validation (exit 2), shellcheck/REUSE cleanliness, zero newline path corruption, and zero orphaned process groups or leftover directories on exit, failure, INT/TERM, or forced cancellation of a TERM-resistant child
---

# task/smoke-parallel-task

## Purpose
Wire all 10 existing smoke parts into `mise-tasks/smoke` in parallel through `dev/smoke_run.py` (passing `SMOKE_RESUME_PARENT="$run_dir"` to `dev/smoke-resume.sh` so outer cleanup removes nested resume artifacts even on forced `SIGKILL`), verify forced TERM-resistant cancellation cleanup, and verify quiet-host `< 90 s` wall-clock completion on `gpc21`. Final vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), depends on `U-5YEEU4OHUMOFNAMA` (`task/smoke-resume-isolation`).

## Scope
In:
- `mise-tasks/smoke`: pre-disk-write CLI/`SMOKE_JOBS` validation (`exit 2`), direct signal-safe `toolchain/env.sh` sourcing + newline path guard, longest-first 10-part JSON manifest passing `SMOKE_RESUME_PARENT` inside `$run_dir` to `smoke-resume`, `--port 0` and isolated keys/logs/`XDG_STATE_HOME` under `$run_dir`, exact original assertions and failure exit codes (`1` for `render_gate_melee`/`render_gate_strike`), and signal-safe runner spawn/wait/cleanup.
- `dev/smoke_run_test.py`: CLI validation, 10-part E2E isolation/exit-code/signal tests, early/spawn-window signal tests, and a forced-cancellation test with a TERM-resistant `smoke-resume` stub proving zero descendants and zero leftover `$HAS_OUT` directories.
- Quiet-host `< 90.0 s` empirical measurement of `mise run smoke` on `gpc21` (`loadavg < 1.5`).
Out: `dev/smoke-resume.sh` (landed by `U-5YEEU4OHUMOFNAMA`), `dev/smoke_run.py`, any `.pmr`, `.c`, `.json`, or `.work/` edits; weakening or removing any existing smoke scenario or assertion.

## Context & constraints
- Final vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`); waits for `U-5YEEU4OHUMOFNAMA` (`task/smoke-resume-isolation`) to merge onto `main`.
- Quiet-host `< 90.0 s` acceptance gate on `gpc21` must be measured empirically when `gpc21` is quiet (`loadavg < 1.5`); never extrapolate from loaded-host runs.
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency (`debian:trixie-slim` CI).

## Next
Implementing parallel `mise-tasks/smoke` with `SMOKE_RESUME_PARENT=$run_dir`, newline-safe `env.sh` handoff, TERM-resistant forced-cancellation regression, and quiet-host `< 90 s` gate on branch `smoke-parallel-task` (`U-5YEEU4OHUMOFNAMA` merged at `09dc7b88`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
