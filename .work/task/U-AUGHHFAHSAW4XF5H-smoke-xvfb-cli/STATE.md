---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Strictly CLI-only dev/smoke_run.py (Python 3.13 stdlib only, zero ps dependency, no public library API) enables Linux PR_SET_CHILD_SUBREAPER and restores SIGCHLD=SIG_DFL at CLI entry, implements the xvfb subcommand (--dir, --screen, --timeout, -- <cmd>...) with exclusive 0700 private subdirs, pre-seeded 0600 FamilyWild auth (zero cookie in argv/env/logs), Xvfb -displayfd -auth -nolisten tcp -noreset, user timeout mapped to exit 124 (including during Xvfb startup), strict validation normalizing ValueError/OverflowError to exit 2 with zero disk writes, and SIGCONT->SIGTERM->SIGKILL + confirmed ECHILD subreaper teardown
  - Subreaper-supervised dev/smoke_xvfb_test.py (reusable supervisor helper with explicit additive readiness+exec+sweep+margin outer timeout budget, zero raw subprocess.run on live-Xvfb CLI calls, explicit Xlib argtypes/restype, and (st_dev, st_ino) socket checks) is wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B and passes with trap-ps on PATH, -W error::ResourceWarning, shellcheck -x, reuse lint, and dp check
---

# task/smoke-xvfb-cli

## Purpose
Implement the standalone, strictly CLI-only `xvfb` subcommand of `dev/smoke_run.py` (Python 3.13 stdlib only, subreaper + isolated `Xvfb -displayfd` + pre-seeded auth + clean teardown) and a reusable subreaper-supervised CLI test suite (`dev/smoke_xvfb_test.py`, wired into `mise-tasks/check/static`) per `D-I6WPQ446W2MWBGAS`, as the first vertical child of `slice/s-parallel-smoke-runs` (support work unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_run.py` (strictly CLI-only, `xvfb` subcommand only):
  - Enables Linux `PR_SET_CHILD_SUBREAPER` and restores `SIGCHLD=SIG_DFL` unconditionally at `main()` startup.
  - `xvfb` subcommand (`--dir`, `--screen`, `--timeout`, `-- <cmd>...`): strict upfront validation (normalizing `ValueError`/`OverflowError` to exit `2` with zero disk writes), exclusive `0700` private dir (clearing setgid), pre-seeded `0600` `FamilyWild` `MIT-MAGIC-COOKIE-1` Xauthority file (zero cookie exposure in argv/env/logs), `Xvfb -displayfd -auth -nolisten tcp -noreset`, `start_new_session=True`, user timeout mapped to exit `124` (including during Xvfb startup), `SIGCONT`->`SIGTERM`->`SIGKILL` process-group teardown + `Xvfb` shutdown + confirmed `ECHILD` subreaper drain (non-zero exit + stderr report if any child survives).
- `dev/smoke_xvfb_test.py`: reusable subreaper supervisor helper (explicit additive `readiness + exec + sweep + margin` outer timeout budget; used uniformly by every live-Xvfb CLI test — zero raw `subprocess.run` on live-Xvfb calls) exercising the `xvfb` CLI with trap `ps` (exit 99) on `PATH`, explicit Xlib `argtypes`/`restype`, `(st_dev, st_ino)` display socket verification, cumulative budget + forced `SIGKILL` cleanup, inherited `SIGCHLD=SIG_IGN`, detached `SIGTERM`-ignoring/`SIGSTOP` grandchildren, and Xvfb startup user timeout `124`.
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest dev/smoke_xvfb_test.py` (`shellcheck -x` clean).
Out: `run` subcommand / manifest parser / server port checks / parallel orchestrator (sibling `U-FJT2QNGAJPZDYO62`, `task/smoke-run-cli`), public Python library API, wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-wire-parallel`), any `.pmr`, `.c`, `.json`, or `.work/` edits, third-party Python packages.

## Context & constraints
- Split from `task/smoke-py-cli` (`ee54dff6` on preserved read-only branch `smoke-py-cli`) after `astra` Verification Pass 1 (`01MB071C86ZZS1NM0CVC10KSAN.10.md`) resolved 7/9 findings (leaving `xvfb` production logic 0H/0M while flagging supervisor outer-timeout budget and direct `subprocess.run` in the test harness, plus `_opt_re` `ValueError` in `run`). Splitting `xvfb` + reusable supervisor (`U-AUGHHFAHSAW4XF5H`) from `run` (`U-FJT2QNGAJPZDYO62`) isolates each vertical layer cleanly.
- Must stay Python 3.13 stdlib only, zero `ps` dependency (`debian:trixie-slim` CI), `shellcheck -x` clean, `reuse lint` clean.

## Next
Branch `smoke-xvfb-cli` off `main`, implement the `xvfb`-only `dev/smoke_run.py`, reusable subreaper supervisor + `dev/smoke_xvfb_test.py`, and `mise-tasks/check/static` hook, verify all gates, and send to independent `astra` review.

## Evidence
- Prior attempt `task/smoke-py-runner` (`6ca4185c`, 4,997 lines) and `task/smoke-py-cli` (`ee54dff6`, 1,927 lines, branch `smoke-py-cli` preserved read-only): `astra` Verification Pass 1 (`01MB071C86ZZS1NM0CVC10KSAN.10.md`) confirmed all `xvfb` production invariants clean (0H/0M), leaving only supervisor budget/usage in tests and `_opt_re` `ValueError` in `run`. Split vertically into `task/smoke-xvfb-cli` (`U-AUGHHFAHSAW4XF5H`) and `task/smoke-run-cli` (`U-FJT2QNGAJPZDYO62`).

## Harvest
- [ ] learning: `Xvfb -auth <empty>` defers `LoadAuthorization()` until first client; pre-seeding a `0o600` `FamilyWild` (`0xFFFF`) `MIT-MAGIC-COOKIE-1` closes the startup window, and `-noreset` prevents server-reset disconnects across sequential X11 clients
- [ ] learning: `Xvfb -displayfd` opens `/tmp/.X11-unix/X<display>` without creating `/tmp/.X<display>-lock`
- [ ] learning: Invoke Python in `mise-tasks/check/static` with `PYTHONDONTWRITEBYTECODE=1 python3 -B` so untracked `__pycache__/` does not pollute checkouts
- [ ] learning: `dev/smoke-resume.sh` sends `SIGSTOP` to `server1`, so any parallel-smoke `INT`/`TERM` trap must send `SIGCONT` before `SIGTERM`/`SIGKILL` to its inner process groups
- [ ] learning: Subreaper test supervisors must size their outer timeout strictly above `readiness + execution + cleanup_sweep` so the outer test runner never kills the supervisor mid-sweep and orphans live `Xvfb` descendants
