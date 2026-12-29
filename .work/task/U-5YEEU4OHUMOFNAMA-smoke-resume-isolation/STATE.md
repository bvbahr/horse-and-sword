---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/smoke-resume.sh binds ephemeral ports (--port 0), runs clients through dev/smoke_run.py xvfb, creates a unique private mktemp -d run directory under $HAS_OUT (or an optional $HAS_OUT-validated SMOKE_RESUME_PARENT without ever touching pre-existing caller files), and unconditionally isolates XDG_STATE_HOME to $run/state
  - dev/smoke-resume.sh preserves all save/resume assertions, rejects invalid ports and newline-containing paths cleanly, defers signal-triggered exit across async spawn and PID registration, stays shellcheck/REUSE/zero-ps clean, and leaves zero orphaned process groups or leftover temp directories on exit, failure, or INT/TERM
---

# task/smoke-resume-isolation

## Purpose
Harden `dev/smoke-resume.sh` for standalone and nested parallel execution: ephemeral server ports (`--port 0`), `dev/smoke_run.py xvfb`, unique per-run isolation under `$HAS_OUT` (with optional `$HAS_OUT`-validated `SMOKE_RESUME_PARENT` so an outer runner can own cleanup even on `SIGKILL`, never deleting caller files), unconditional private `XDG_STATE_HOME`, and signal-safe child registration/teardown per `D-I6WPQ446W2MWBGAS` and `L-ITO7S6YQHK2GQVBY`. Split from `smoke-wire-parallel` so `dev/smoke-resume.sh` lands cleanly ahead of `task/smoke-parallel-task` (`U-45NQSILCKV2TSKPY`).

## Scope
In:
- `dev/smoke-resume.sh`: `mktemp -d` under `$HAS_OUT` or validated `$HAS_OUT`-contained `SMOKE_RESUME_PARENT` (absolute, existing dir, `cd -P` prefix check, zero `rm` of caller files), unconditional `XDG_STATE_HOME=$run/state`, direct signal-safe `toolchain/env.sh` sourcing + newline path guard, `port_of` guard, `dev/smoke_run.py xvfb`, deferred-exit spawn/PID registration, and `SIGCONT`-first teardown with retry.
- `dev/smoke_run_test.py`: standalone, concurrent, external-`XDG_STATE_HOME`, valid/invalid `SMOKE_RESUME_PARENT` (symlink escape, outside `$HAS_OUT`, existing-dir sentinel preservation), `port_of`, apostrophe-path stub wrapper, and early/spawn-window + mid-`SIGSTOP` signal tests for `dev/smoke-resume.sh`.
Out: `mise-tasks/smoke` (owned by sibling `U-45NQSILCKV2TSKPY`), `dev/smoke_run.py`, any `.pmr`, `.c`, `.json`, or `.work/` edits; weakening or removing any existing smoke-resume assertion.

## Context & constraints
- Narrowed vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), unblocks sibling `U-45NQSILCKV2TSKPY` (`task/smoke-parallel-task`).
- Preserved reference branch `smoke-wire-parallel` (`e6162627`) holds prior `dev/smoke-resume.sh` and test work.
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency (`debian:trixie-slim` CI).

## Next
Finalizing and closing `U-5YEEU4OHUMOFNAMA` after `--no-ff` merge `09dc7b88` and full post-merge verification.

## Evidence
- Branch `smoke-resume-isolation` (`8cd73149`, Fix Round 1 `871afed0`) merged `--no-ff` onto `main` at `09dc7b88`.
- Independent `astra` Verification Pass 1 (`01MB13XVEZ69RK1T6P52BPWSCX.11.md`): `APPROVE` (`0H/0M/0L`, Criteria 1 & 2 PASS).
- Post-merge full gates on `09dc7b88`:
  - `mise run check`: PASS (`205.72 s`, `check:records` `ok (1 root)` + full Pomar/shellcheck/REUSE + 5 + 8 + 14 Python unittest suites).
  - `PYTHONWARNINGS=error::ResourceWarning` (`27/27` in `72.676 s`): PASS.
  - `PYTHONOPTIMIZE=1` (`27/27` in `117.866 s`): PASS.
  - Standalone `dev/smoke-resume.sh` on real built `server`/`client`: PASS (`smoke-resume: the saved battle went on, and its player got their seat back by their key`), zero `$HAS_OUT/smoke-resume.*` leftovers, zero `__pycache__/`.
  - `dp check`: `ok (1 root)`; `reuse lint --quiet`: exit `0`.

## Harvest
- [x] learning: Bash trap-exit deferral across async spawn/PID registration, signal-shielded `env.sh` subshell, and physical newline-safe path resolution -> recorded as `L-RS62HVYIYGK43INE`.
