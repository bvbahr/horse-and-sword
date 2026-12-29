---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Standalone shared dev/smoke_test_supervisor.py (Python 3.13 stdlib only, zero ps dependency) implements Linux PR_SET_CHILD_SUBREAPER supervised execution with explicit additive readiness+exec+sweep+margin outer timeout budgets, fault-resilient finally teardown (directory snapshot errors or cleanup failures never abort descendant SIGCONT/SIGTERM/SIGKILL/ECHILD sweeping and are surfaced explicitly in the returned report), and safe no-follow smoke-xvfb-* cleanup
  - Dedicated dev/smoke_test_supervisor_test.py tests normal/signal/timeout exit reporting, cumulative stage budget + outer timeout guard, SIGTERM-ignoring and SIGSTOP descendant reaping to confirmed ECHILD, pre-sweep leaked_xvfb_dirs_before capture (including child deleting its dir on SIGTERM), and fault-injected os.listdir PermissionError/vanished-parent resilience without aborting process teardown; wired into mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning with shellcheck, reuse lint, and dp check green
---

# task/smoke-test-supervisor

## Purpose
Extract the shared Linux `PR_SET_CHILD_SUBREAPER` test supervisor out of `dev/smoke_xvfb_test.py` into a standalone, fault-tested module (`dev/smoke_test_supervisor.py` + `dev/smoke_test_supervisor_test.py`) so both `dev/smoke_xvfb_test.py` (`U-AUGHHFAHSAW4XF5H`) and `dev/smoke_run_test.py` (`U-FJT2QNGAJPZDYO62`) consume one reviewed, exception-safe supervisor without cross-importing test suites (support work unblocking `U-4MLO2YODSWDTYEVM` `slice/s-m2-gates`).

## Scope
In:
- `dev/smoke_test_supervisor.py`: standalone Python 3.13 stdlib-only shared test helper providing `run_supervised(...)` (plus shared no-follow tree removal helper and `prctl` subreaper runner) with explicit additive `readiness + exec + sweep + margin` outer timeout budget, fault-resilient `finally:` teardown (catching `OSError` around pre-sweep and post-sweep directory inspection/cleanup so `PermissionError` or vanished parent directories NEVER abort descendant `SIGCONT`/`SIGTERM`/`SIGKILL`/`ECHILD` sweeping, and surfacing any snapshot/cleanup errors explicitly in the returned report).
- `dev/smoke_test_supervisor_test.py`: dedicated unittest suite exercising normal/signal/timeout exits, additive outer timeout budget + cumulative stages, `SIGTERM`-ignoring + `SIGSTOP` detached grandchildren reaped to confirmed `ECHILD`, pre-sweep `leaked_xvfb_dirs_before` capture when a child deletes its directory on `SIGTERM`, and fault injection where `sweep_xvfb_parent` raises `PermissionError` or disappears mid-run while still reaping all descendants cleanly and reporting the snapshot error.
- `mise-tasks/check/static`: run `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest dev/smoke_test_supervisor_test.py` (`shellcheck -x` clean).
Out: `dev/smoke_run.py` (`xvfb` or `run` CLI), Xvfb/Xlib integration tests (`U-AUGHHFAHSAW4XF5H`), `run` subcommand tests (`U-FJT2QNGAJPZDYO62`), wiring `mise-tasks/smoke` (`U-5YEEU4OHUMOFNAMA`), any `.pmr`, `.c`, `.json`, or `.work/` edits, third-party Python packages.

## Context & constraints
- Extracted after `astra` Verification Pass 1 (`01MB0C4Z3XBGV6ZJD9VNME1YE2.8.md`) on `task/smoke-xvfb-cli` (`d81b3996`, preserved read-only on branch `smoke-xvfb-cli`) resolved all 3 Round 1 findings and confirmed `dev/smoke_run.py` production code clean (0H/0M/0L), leaving 1 Medium exclusively in the embedded supervisor `finally:` block (`os.listdir(parent)` unguarded before descendant sweep).
- Must stay Python 3.13 stdlib only, zero `ps` dependency, `-W error::ResourceWarning` clean, zero `__pycache__/`, `shellcheck -x` clean, `reuse lint` clean.

## Next
Scrapped per `D-RQ22FRPXTSJNXIVN`: unmerged branch `smoke-test-supervisor` (`7a6fc78e`) kept untouched for owner code-fate decision; smoke CLI tests move to lightweight in-process `PR_SET_CHILD_SUBREAPER` + per-test `TemporaryDirectory()` isolation in `U-AUGHHFAHSAW4XF5H` and `U-FJT2QNGAJPZDYO62`.

## Evidence
- Round 1 (`2a5aa74a`) + Fix Round 1 (`7a6fc78e`, 17/17 tests under `-W error::ResourceWarning`) grew to 2,648 lines across `dev/smoke_test_supervisor.py` and `dev/smoke_test_supervisor_test.py`.
- `astra` Verification Pass 1 (`01MB0FXDS1Q3QEBBFYC2TFP2XW.11.md`) returned `REQUEST CHANGES` (1 High: root-guard tests passed real `/.`, `/tmp/..`, `.`, `..` to `rmtree_nofollow`; 2 Medium: emergency teardown stops and kills the nested subreaper without reaping zombies under non-reaping PID 1; `/proc`-failure fallback `killpg` reuses a reaped child's PGID).
- Stopped under `dev-drive` `Reviews end` and scrapped via `D-RQ22FRPXTSJNXIVN`: making the dedicated `unittest` process itself the single subreaper with per-test `tempfile.TemporaryDirectory()` eliminates the nested-subreaper paradox, custom `rmtree_nofollow`, shared-`/tmp` sweeping, and recycled-PGID `killpg` by construction. Unmerged branch `smoke-test-supervisor` (`7a6fc78e`) is preserved untouched pending owner code-fate call.

## Harvest
- [x] decision: use in-process `PR_SET_CHILD_SUBREAPER` + per-test `TemporaryDirectory()` isolation for smoke CLI tests instead of a nested two-process test supervisor — `D-RQ22FRPXTSJNXIVN`
