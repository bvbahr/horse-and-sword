---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Strictly CLI-only dev/smoke_run.py (Python 3.13 stdlib only, zero ps dependency, no public library API) enables Linux PR_SET_CHILD_SUBREAPER and restores SIGCHLD=SIG_DFL at CLI entry, implements the xvfb subcommand (--dir, --screen, --timeout, -- <cmd>...) with exclusive 0700 private subdirs, pre-seeded 0600 FamilyWild auth (zero cookie in argv/env/logs), Xvfb -displayfd -auth -nolisten tcp -noreset, user timeout mapped to exit 124 (including during Xvfb startup), strict validation normalizing ValueError/OverflowError to exit 2 with zero disk writes, and bounded SIGCONT->SIGTERM->SIGKILL + confirmed ECHILD subreaper teardown
  - Clean dev/smoke_xvfb_test.py imports the shared in-process dev/smoke_test_harness.py (U-MJPV2R4WPK36URPH, D-RQ22FRPXTSJNXIVN), exercises xvfb lifecycle/auth/-noreset/concurrent displays/signals/drain-phase cancellation/timeouts/bounded teardown with trap-ps on PATH, is wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning, and passes shellcheck -x, reuse lint, and dp check
---

# task/smoke-xvfb-cli

## Purpose
Implement the standalone, strictly CLI-only `xvfb` subcommand of `dev/smoke_run.py` (Python 3.13 stdlib only, subreaper + isolated `Xvfb -displayfd` + pre-seeded auth + bounded clean teardown) and a concise `dev/smoke_xvfb_test.py` built on the shared in-process `dev/smoke_test_harness.py` (`U-MJPV2R4WPK36URPH`, `D-RQ22FRPXTSJNXIVN`), wired into `mise-tasks/check/static`, as a vertical child of `slice/s-parallel-smoke-runs` (support work unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_run.py` (strictly CLI-only, `xvfb` subcommand only; Criterion 1 already verified `0H/0M/0L` at `61ceaa68` on read-only reference branch `smoke-xvfb-inproc`).
- `dev/smoke_xvfb_test.py`: `xvfb` CLI integration + unit test suite importing `dev/smoke_test_harness.py` (no duplicated subreaper/signal harness; fixes the 2 Low probe nits from `61ceaa68` — idempotent `drain_ign_code` marker and retaining `Popen` ref until `os._exit(0)`).
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning -m unittest dev/smoke_xvfb_test.py` (`shellcheck -x` clean).
Out: shared in-process subreaper test harness (`U-MJPV2R4WPK36URPH`), nested two-process test supervisor (scrapped per `D-RQ22FRPXTSJNXIVN`), `run` subcommand (`U-FJT2QNGAJPZDYO62`), wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (`U-5YEEU4OHUMOFNAMA`), public Python library API, any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Depends on `U-MJPV2R4WPK36URPH` (`task/smoke-test-harness`) merging onto `main` first.
- Reference branch `smoke-xvfb-inproc` (`61ceaa68`, preserved read-only): `astra` Verification Pass 1 (`01MB0KMX8YYM5QMAM7V3Z315M1.12.md`) passed Criterion 1 (`dev/smoke_run.py`, 0H/0M/0L) and flagged only the inline test-harness termination design (extracted into `U-MJPV2R4WPK36URPH`) plus 2 Low probe nits in `dev/smoke_xvfb_test.py`.
- Must stay Python 3.13 stdlib only, zero `ps` dependency (`debian:trixie-slim` CI), `shellcheck -x` clean, `reuse lint` clean.

## Next
Branch `smoke-xvfb-cli-inproc` off `main` (which now ships `dev/smoke_test_harness.py` via `8f07d3e8`), port `61ceaa68:dev/smoke_run.py` verbatim plus a concise `dev/smoke_xvfb_test.py` importing `dev/smoke_test_harness.py` (with both Low probe nits fixed), wire into `mise-tasks/check/static`, and send to `astra` Round 1 review.

## Evidence
- Reference `smoke-xvfb-inproc` (`61ceaa68`): `astra` Verification Pass 1 (`01MB0KMX8YYM5QMAM7V3Z315M1.12.md`) returned Criterion 1 PASS (`dev/smoke_run.py` 0H/0M/0L including post-drain `cancel.signal_num`); extracted shared in-process test harness into `U-MJPV2R4WPK36URPH` under `Reviews end`.

## Harvest
- [ ] learning: `Xvfb -auth <empty>` defers `LoadAuthorization()` until first client; pre-seeding a `0o600` `FamilyWild` (`0xFFFF`) `MIT-MAGIC-COOKIE-1` closes the startup window, and `-noreset` prevents server-reset disconnects across sequential X11 clients
- [ ] learning: `Xvfb -displayfd` opens `/tmp/.X11-unix/X<display>` without creating `/tmp/.X<display>-lock`
- [ ] learning: Invoke Python in `mise-tasks/check/static` with `PYTHONDONTWRITEBYTECODE=1 python3 -B` so untracked `__pycache__/` does not pollute checkouts
- [ ] learning: `dev/smoke-resume.sh` sends `SIGSTOP` to `server1`, so any parallel-smoke `INT`/`TERM` trap must send `SIGCONT` before `SIGTERM`/`SIGKILL` to its inner process groups
- [ ] learning: Subreaper test supervisors must size their outer timeout strictly above `readiness + execution + cleanup_sweep` so the outer test runner never kills the supervisor mid-sweep and orphans live `Xvfb` descendants
