---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Strictly CLI-only dev/smoke_run.py (Python 3.13 stdlib only, zero ps dependency, no public library API) enables Linux PR_SET_CHILD_SUBREAPER and restores SIGCHLD=SIG_DFL at CLI entry, implements the xvfb subcommand (--dir, --screen, --timeout, -- <cmd>...) with exclusive 0700 private subdirs, pre-seeded 0600 FamilyWild auth (zero cookie in argv/env/logs), Xvfb -displayfd -auth -nolisten tcp -noreset, user timeout mapped to exit 124 (including during Xvfb startup), strict validation normalizing ValueError/OverflowError to exit 2 with zero disk writes, and bounded SIGCONT->SIGTERM->SIGKILL + confirmed ECHILD subreaper teardown
  - Thin dev/smoke_xvfb_test.py imports the reviewed shared dev/smoke_test_supervisor.py (zero duplicated supervisor code, zero raw subprocess.run on live-Xvfb CLI calls, explicit Xlib argtypes/restype, and (st_dev, st_ino) socket checks), is wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B, and passes with trap-ps on PATH, -W error::ResourceWarning, shellcheck -x, reuse lint, and dp check
---

# task/smoke-xvfb-cli

## Purpose
Implement the standalone, strictly CLI-only `xvfb` subcommand of `dev/smoke_run.py` (Python 3.13 stdlib only, subreaper + isolated `Xvfb -displayfd` + pre-seeded auth + bounded clean teardown) and a thin `dev/smoke_xvfb_test.py` consuming `dev/smoke_test_supervisor.py` (wired into `mise-tasks/check/static`) per `D-I6WPQ446W2MWBGAS`, as the second vertical child of `slice/s-parallel-smoke-runs` (waits for `U-OKDBZKFTKYZFT6DW` `task/smoke-test-supervisor`; support work unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_run.py` (strictly CLI-only, `xvfb` subcommand only):
  - Enables Linux `PR_SET_CHILD_SUBREAPER` and restores `SIGCHLD=SIG_DFL` unconditionally at `main()` startup.
  - `xvfb` subcommand (`--dir`, `--screen`, `--timeout`, `-- <cmd>...`): strict upfront validation requiring `--` before the command (normalizing `ValueError`/`OverflowError` to exit `2` with zero disk writes), exclusive `0700` private dir (clearing setgid), pre-seeded `0600` `FamilyWild` `MIT-MAGIC-COOKIE-1` Xauthority file (zero cookie exposure in argv/env/logs), `Xvfb -displayfd -auth -nolisten tcp -noreset`, `start_new_session=True`, user timeout mapped to exit `124` (including during Xvfb startup), bounded `SIGCONT`->`SIGTERM`->`SIGKILL` process-group teardown (`proc.wait(timeout=...)`) + `Xvfb` shutdown + confirmed `ECHILD` subreaper drain (non-zero exit + stderr report if any child survives).
- `dev/smoke_xvfb_test.py`: thin Xvfb integration + CLI unit test suite importing `dev/smoke_test_supervisor.py` (zero duplicated supervisor code, zero raw `subprocess.run` on live-Xvfb calls) exercising the `xvfb` CLI with trap `ps` (exit 99) on `PATH`, explicit Xlib `argtypes`/`restype`, `(st_dev, st_ino)` display socket verification, inherited `SIGCHLD=SIG_IGN`, detached `SIGTERM`-ignoring/`SIGSTOP` grandchildren, bounded `_teardown_pgid` waits, and Xvfb startup user timeout `124`.
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest dev/smoke_xvfb_test.py` (`shellcheck -x` clean).
Out: shared test supervisor (`U-OKDBZKFTKYZFT6DW`, `task/smoke-test-supervisor`), `run` subcommand / manifest parser / server port checks / parallel orchestrator (sibling `U-FJT2QNGAJPZDYO62`, `task/smoke-run-cli`), public Python library API, wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-wire-parallel`), any `.pmr`, `.c`, `.json`, or `.work/` edits, third-party Python packages.

## Context & constraints
- Reference branch `smoke-xvfb-cli` (`d81b3996`, preserved read-only): `astra` Verification Pass 1 (`01MB0C4Z3XBGV6ZJD9VNME1YE2.8.md`) resolved all 3 Round 1 findings and confirmed `dev/smoke_run.py` clean (0H/0M/0L), leaving only 1 Medium in the embedded supervisor `finally:` block, which is now extracted cleanly into `U-OKDBZKFTKYZFT6DW` (`task/smoke-test-supervisor`).
- Must stay Python 3.13 stdlib only, zero `ps` dependency (`debian:trixie-slim` CI), `shellcheck -x` clean, `reuse lint` clean.

## Next
Wait for `U-OKDBZKFTKYZFT6DW` (`task/smoke-test-supervisor`) to merge onto `main`, then rebase/port the clean `dev/smoke_run.py` (`d81b3996`) + thin `dev/smoke_xvfb_test.py` importing `dev/smoke_test_supervisor.py` and run `astra` review.

## Evidence
- Reference `smoke-xvfb-cli` (`d81b3996`): `astra` Verification Pass 1 (`01MB0C4Z3XBGV6ZJD9VNME1YE2.8.md`) resolved all 3 Round 1 findings and confirmed `dev/smoke_run.py` production code 0H/0M/0L; extracted the embedded supervisor into `U-OKDBZKFTKYZFT6DW` (`task/smoke-test-supervisor`) under `Reviews end`.

## Harvest
- [ ] learning: `Xvfb -auth <empty>` defers `LoadAuthorization()` until first client; pre-seeding a `0o600` `FamilyWild` (`0xFFFF`) `MIT-MAGIC-COOKIE-1` closes the startup window, and `-noreset` prevents server-reset disconnects across sequential X11 clients
- [ ] learning: `Xvfb -displayfd` opens `/tmp/.X11-unix/X<display>` without creating `/tmp/.X<display>-lock`
- [ ] learning: Invoke Python in `mise-tasks/check/static` with `PYTHONDONTWRITEBYTECODE=1 python3 -B` so untracked `__pycache__/` does not pollute checkouts
- [ ] learning: `dev/smoke-resume.sh` sends `SIGSTOP` to `server1`, so any parallel-smoke `INT`/`TERM` trap must send `SIGCONT` before `SIGTERM`/`SIGKILL` to its inner process groups
- [ ] learning: Subreaper test supervisors must size their outer timeout strictly above `readiness + execution + cleanup_sweep` so the outer test runner never kills the supervisor mid-sweep and orphans live `Xvfb` descendants
