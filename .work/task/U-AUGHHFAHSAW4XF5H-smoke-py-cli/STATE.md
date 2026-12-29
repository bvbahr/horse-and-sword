---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Strictly CLI-only dev/smoke_run.py (Python 3.13 stdlib only, zero ps dependency, no public library API) enables Linux PR_SET_CHILD_SUBREAPER unconditionally at CLI entry, implements isolated Xvfb -displayfd in 0700 private subdirs with pre-seeded 0600 FamilyWild auth (no cookie in argv/env/logs), canonical --run-dir with unique slug-scoped log/state destinations, ephemeral server --port 0 readiness/liveness checks, physical-core LP_NUM_THREADS capping, strict jobs (1..1024) validation, bounded parallel execution with fail-fast CANCELLED sibling diagnostics, full-log regex checks, and zero-orphan/zero-zombie teardown across exit, failure, SIGINT, and SIGTERM
  - Subreaper-supervised dev/smoke_run_test.py wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B passes with a trap-ps on PATH and -W error::ResourceWarning, verifying CLI validation (exit 2), Xvfb 0700/auth accept+reject/4x concurrency, server port/early-death checks, SIGINT/SIGTERM/SIGSTOP process-group teardown and zero-zombie reaping, parallel fail-fast PASS/FAIL/CANCELLED + full-log regex checks, and forced SIGKILL supervisor cleanup
---

# task/smoke-py-cli

## Purpose
Implement a compact, strictly CLI-only Python 3.13 stdlib isolated-Xvfb and bounded parallel process-group smoke runner (`dev/smoke_run.py`) and subreaper-supervised CLI test suite (`dev/smoke_run_test.py`, wired into `mise-tasks/check/static`) per `D-I6WPQ446W2MWBGAS`, as the first vertical child of `slice/s-parallel-smoke-runs` (support work unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_run.py` (strictly CLI-only, no public library API):
  - Enables Linux `PR_SET_CHILD_SUBREAPER` unconditionally at `main()` startup so all reparented descendants are reaped cleanly with zero PID 1 dependency.
  - `xvfb` subcommand (`--dir`, `--screen`, `--timeout`, `-- <cmd>...`): exclusive `0700` private dir (clearing setgid), pre-seeded `0600` `FamilyWild` `MIT-MAGIC-COOKIE-1` Xauthority file (zero cookie exposure in argv/env/logs), `Xvfb -displayfd -auth -nolisten tcp -noreset`, `start_new_session=True`, `SIGCONT`->`SIGTERM`->`SIGKILL` process-group teardown + `Xvfb` shutdown + full subreaper waitpid drain.
  - `run` subcommand (`--run-dir`, `--jobs`, `--manifest`): upfront validation (`exit 2`, zero disk writes on error), single canonicalized `os.path.realpath(run_dir)` with strict unique slug part names (`<canonical_run_dir>/<slug>.log`, `<slug>.state`, `<slug>.server.log` eliminating path/symlink log collisions by construction), direct and server+client (`--port 0` readiness + post-client liveness) modes, physical-core `LP_NUM_THREADS` capping, bounded parallel execution (`1..1024`), full-log regex verification, fail-fast sibling cancellation preserving nonempty logs under neutral `CANCELLED` headers and exact triggering exit codes, and full descendant reaping.
- `dev/smoke_run_test.py`: subreaper-supervised stdlib `unittest` suite exercising the CLI with trap `ps` (exit 99) on `PATH`, covering every invariant including forced `SIGKILL` escalation cleanup.
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest dev/smoke_run_test.py` (`shellcheck -x` clean).
Out: Public Python library API (`run_parallel`), wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-wire-parallel`), any `.pmr`, `.c`, `.json`, or `.work/` edits, third-party Python packages.

## Context & constraints
- Rescoped from `task/smoke-py-runner` (4,997 lines on preserved branch `smoke-py-runner` `6ca4185c`) after `astra` Verification Pass 1 (`01MAYG9TTE9HY69Y1A478ZCGBK.8.md`) stopped it under `Reviews end` with 3 Mediums caused by the dual library/CLI split, arbitrary per-part `--log` path collision handling, and ad-hoc `stray_xvfb_root` test cleanup.
- Dropping the public library contract, fixing log/state destinations under one canonical `--run-dir` + unique part slugs, and wrapping CLI tests in a subreaper supervisor eliminates all 3 failure classes by construction while cutting complexity dramatically.
- Must stay Python 3.13 stdlib only, zero `ps` dependency (`debian:trixie-slim` CI), `shellcheck -x` clean, `reuse lint` clean.

## Next
Branch `smoke-py-cli` off `main`, implement the compact CLI-only `dev/smoke_run.py` and subreaper-supervised `dev/smoke_run_test.py` + `mise-tasks/check/static` hook, verify all gates, and send to independent `astra` review.

## Evidence
- Prior attempt `task/smoke-py-runner` (`6ca4185c`, 4,997 lines, preserved read-only on branch `smoke-py-runner`): stopped under `Reviews end` after `astra` Verification Pass 1 (`01MAYG9TTE9HY69Y1A478ZCGBK.8.md`) resolved High 1/2 and Medium 4/6 while leaving 3 Mediums (library subreaper gap, `realpath`-vs-`abspath` log collision, ad-hoc test `SIGKILL` cleanup). Rescoped to strictly CLI-only `task/smoke-py-cli`.

## Harvest
- [ ] learning: `Xvfb -auth <empty>` defers `LoadAuthorization()` until first client; pre-seeding a `0o600` `FamilyWild` (`0xFFFF`) `MIT-MAGIC-COOKIE-1` closes the startup window, and `-noreset` prevents server-reset disconnects across sequential X11 clients
- [ ] learning: `Xvfb -displayfd` opens `/tmp/.X11-unix/X<display>` without creating `/tmp/.X<display>-lock`
- [ ] learning: Invoke Python in `mise-tasks/check/static` with `PYTHONDONTWRITEBYTECODE=1 python3 -B` so untracked `__pycache__/` does not pollute checkouts
- [ ] learning: `dev/smoke-resume.sh` sends `SIGSTOP` to `server1`, so any parallel-smoke `INT`/`TERM` trap must send `SIGCONT` before `SIGTERM`/`SIGKILL` to its inner process groups
