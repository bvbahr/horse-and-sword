---
phase: execute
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
Implement `dev/smoke-resume.sh` hardening (`SMOKE_RESUME_PARENT` validated inside `$HAS_OUT`, direct signal-safe `env.sh` sourcing with newline guard) and unit/integration tests on branch `smoke-resume-isolation`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
