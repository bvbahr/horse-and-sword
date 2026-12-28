---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/smoke_run.py (Python 3.13 stdlib only, zero ps dependency) implements atomic Xvfb -displayfd isolation in exclusive 0700 private subdirs with stdin-only xauth, ephemeral server readiness/port parsing, physical-core LP_NUM_THREADS capping, strict SMOKE_JOBS (1..1024) validation, bounded parallel process-group execution with fail-fast CANCELLED sibling diagnostic preservation, and zero-orphan os.killpg teardown on exit, failure, SIGINT, and SIGTERM
  - dev/smoke_run_test.py wired into mise-tasks/check/static passes with a trap-ps on PATH, verifying CLI validation (exit 2), Xvfb displayfd/symlink/0700/lock-fd safety, live X11 auth accept/reject with stdin-only cookies and redacted diagnostics, concurrency, server port/early-death checks, SIGINT/SIGTERM process-group teardown and zombie reaping, and parallel fail-fast PASS/FAIL/CANCELLED output preservation
---

# task/smoke-py-runner

## Purpose
Implement the standalone Python 3.13 stdlib isolated-Xvfb and bounded parallel process-group smoke runner (`dev/smoke_run.py`) and its comprehensive unit/integration test suite (`dev/smoke_run_test.py`, wired into `mise-tasks/check/static`) per `D-I6WPQ446W2MWBGAS`, as the first vertical child of `slice/s-parallel-smoke-runs` (support unblocking `U-4MLO2YODSWDTYEVM`).

## Scope
In:
- `dev/smoke_run.py`: Python 3.13 stdlib runner offering:
  - `xvfb` subcommand (`--dir`, `--screen`, `--` `<cmd>...`): atomic `Xvfb -displayfd`, exclusive `0700` private dir (`os.chmod(..., 0o700)` clearing setgid), `secrets.token_hex(16)` `MIT-MAGIC-COOKIE-1` fed strictly over `xauth source -` stdin, `start_new_session=True` + `os.killpg` cleanup on exit/failure/`SIGINT`/`SIGTERM`, exact child exit-code propagation (`128 + sig` on signal).
  - Reusable library functions + `run` subcommand for running named smoke parts (direct command or server+client with `--port 0` stderr readiness/port parsing and server liveness check) in bounded parallel (`SMOKE_JOBS` / `--jobs`, validated `1..1024`, Mesa `LP_NUM_THREADS` physical-core capping), fail-fast sibling cancellation preserving nonempty interrupted-sibling logs under neutral `CANCELLED` headers without changing the triggering exit code, and completion-count guard before exit 0.
- `dev/smoke_run_test.py`: stdlib `unittest` suite covering every invariant with zero `ps` dependency (tested with a trap `ps` exiting 99 on `PATH`), fd-safe lock check (`O_RDONLY|O_NOFOLLOW|O_NONBLOCK` + `fstat`), live X11 auth accept/reject passing cookies strictly over stdin and never logging raw cookies, 4x concurrent displays, 2x shared-dir runs, `SIGINT`/`SIGTERM` process-group teardown + zombie reaping, and parallel scheduler fail-fast + `CANCELLED` diagnostics.
- `mise-tasks/check/static`: invoke `python3 -m unittest dev/smoke_run_test.py`.
Out: Wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-wire-parallel`); any `.pmr`, `.c`, `.json`, or `.work/` edits; any third-party Python packages.

## Context & constraints
- First vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`), implementing `D-I6WPQ446W2MWBGAS`.
- Must stay Python 3.13 stdlib only, zero `ps` dependency (`debian:trixie-slim` CI), `shellcheck -x` clean on `mise-tasks/check/static`, `reuse lint` clean, and portable across `gpc21` and Ubuntu 24.04 / Debian 13 CI containers.
- Build/test temp files stay under `$HAS_OUT` / `tempfile` (never polluting the repo tree).

## Next
Launch Slot 2 coder worker in worktree `/scratch/agent1/horse-and-sword/smoke-py-runner` to implement `dev/smoke_run.py`, `dev/smoke_run_test.py`, and `mise-tasks/check/static`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
