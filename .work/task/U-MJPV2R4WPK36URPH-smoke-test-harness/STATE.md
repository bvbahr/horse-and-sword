---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Shared in-process dev/smoke_test_harness.py (Python 3.13 stdlib only, per D-RQ22FRPXTSJNXIVN) provides PR_SET_CHILD_SUBREAPER + SIGCHLD=SIG_DFL setup/teardown, KeyboardInterrupt-subclass SIGTERM unwinding with re-entrant teardown deferral and atexit drain, unreaped-child killpg teardown, confirmed-ECHILD descendant draining, ExitStack TemporaryFile CLI execution, Xlib ctypes bindings, and (st_dev, st_ino) socket checks with zero nested subreaper or custom rmtree
  - Focused dev/smoke_test_harness_test.py proves detached SIGSTOP grandchild detection and confirmed-ECHILD reaping, re-entrant signal deferral, in-process unittest.TestSuite SIGTERM abort unwinding (no nested subreaper; child inherits SIGTERM=SIG_DFL; subsequent tests skipped), and ready_timeout cleanup; wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning and passing shellcheck -x, reuse lint, and dp check
---

# task/smoke-test-harness

## Purpose
Provide the small, shared, strictly in-process `PR_SET_CHILD_SUBREAPER` + `SIGCHLD=SIG_DFL` `unittest` isolation module (`dev/smoke_test_harness.py`) and its focused in-process test suite (`dev/smoke_test_harness_test.py`) per `D-RQ22FRPXTSJNXIVN`, shared by `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) and `U-FJT2QNGAJPZDYO62` (`task/smoke-run-cli`) under `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`, unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_test_harness.py`: Python 3.13 stdlib-only shared in-process test isolation helper (`set_up_subreaper_module`, `tear_down_subreaper_module`, `TestTerminated(KeyboardInterrupt)`, `defer_termination`, `CliResult`, `direct_child_pids`, `reap_ready`, `stop_unreaped_proc`, `snapshot_and_drain_descendants`, `read_temp`, `run_cli`, `load_xlib`, `assert_socket_gone_or_replaced`, `leaked_xvfb_dirs`, `create_trap_ps_dir`, and shared probe snippets). Zero nested subreaper, zero custom `rmtree_nofollow`, zero shared `/tmp` sweep, zero `ps` dependency.
- `dev/smoke_test_harness_test.py`: focused in-process test suite proving detached `SIGSTOP` grandchild detection and confirmed-`ECHILD` reaping (without post-`ECHILD` `/proc/<pid>` reuse checks), re-entrant `defer_termination`, real in-process `unittest.TestSuite` `SIGTERM` abort unwinding (zero nested subreaper; child inherits `SIGTERM=SIG_DFL`; detached `SIGSTOP` grandchild drained to `ECHILD`; subsequent test skipped), `ready_timeout_s` cleanup, trap-`ps`, explicit Xlib `argtypes`/`restype`, and `(st_dev, st_ino)` socket identity checks.
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning -m unittest dev/smoke_test_harness_test.py` (`shellcheck -x` clean).
Out: `dev/smoke_run.py` (`U-AUGHHFAHSAW4XF5H` / `U-FJT2QNGAJPZDYO62`), `dev/smoke_xvfb_test.py`, `dev/smoke_run_test.py`, `mise-tasks/smoke`, `dev/smoke-resume.sh`, nested helper subreaper processes, `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Extracted cleanly from `U-AUGHHFAHSAW4XF5H` after `astra` Verification Pass 1 (`01MB0KMX8YYM5QMAM7V3Z315M1.12.md`) passed `dev/smoke_run.py` (Criterion 1 `0H/0M/0L` on `61ceaa68`) and surfaced two `unittest` termination defects in the inline test harness (`_TestTerminated` inheriting `BaseException` instead of `KeyboardInterrupt`, and a regression test spawning a nested `setUpModule()` subreaper).
- Must stay Python 3.13 stdlib only, zero `ps` dependency, REUSE `EUPL-1.2` compliant, `shellcheck -x` clean, zero `__pycache__/` left behind, clean under `-W error::ResourceWarning` and `PYTHONWARNINGS=error::ResourceWarning`.

## Next
Finalize and close `U-MJPV2R4WPK36URPH` now that `8f07d3e8` passed post-merge `mise run check`.

## Evidence
- Branch `smoke-test-harness` commits `ce6eb276` + Fix Round 1 `60422a21` merged `--no-ff` onto `main` (`8f07d3e8`): `dev/smoke_test_harness.py` (392 lines), `dev/smoke_test_harness_test.py` (513 lines), `mise-tasks/check/static` (+1 line).
- Independent `astra` Verification Pass 1 (`01MB0P8M9W3S5WHZK82N2Z588T.10.md`): `APPROVE — 0H / 0M / 0L`, Criterion 1 PASS, Criterion 2 PASS (all 3 Round 1 findings resolved: missed readiness-signal explicit failure + race regressions, worker-bound pidfd targeting + `EBADF` cleanup check, explicit `PYTHONOPTIMIZE=1`-safe `SIGTERM=SIG_DFL` check).
- Post-merge gates on `main` (`8f07d3e8`): `mise run check` exit 0 (`239.95s`, including `dev/smoke_test_harness_test.py` `5/5` in `1.272s`, `shellcheck -x`, `reuse lint`, `dp check`), `PYTHONWARNINGS=error::ResourceWarning` `5/5` in `1.314s`, `PYTHONOPTIMIZE=1` `5/5` in `1.837s`, zero `__pycache__/`.

## Harvest
- [x] learning: recorded `L-NTWPPCWVMWA5EU24` covering `KeyboardInterrupt` unwinding, `defer_termination()` setup/teardown windows, synthetic inner-suite `__module__`, and `python-build-standalone` `pidfd` syscall fallback.
