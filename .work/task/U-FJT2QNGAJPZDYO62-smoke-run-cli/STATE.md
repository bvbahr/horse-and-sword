---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - dev/smoke_run.py adds the strictly CLI-only run subcommand (--run-dir, --jobs 1..1024, --manifest) with upfront validation normalizing ValueError/OverflowError/re.error/MemoryError to exit 2 with zero disk writes, unique derived destinations (<slug>.log/.state/.server.log), O_NOFOLLOW/S_ISREG/nlink==1 log open and read, ephemeral server --port 0 readiness + post-client liveness, physical-core LP_NUM_THREADS capping, bounded parallel execution with fail-fast CANCELLED sibling diagnostics, full-log regex checks, and confirmed ECHILD subreaper teardown
  - dev/smoke_run_test.py uses lightweight in-process PR_SET_CHILD_SUBREAPER + SIGCHLD=SIG_DFL isolation and per-test tempfile.TemporaryDirectory() directories per D-RQ22FRPXTSJNXIVN, runs in mise-tasks/check/static via PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning with a trap-ps on PATH, and passes all checks including shellcheck, reuse lint, and dp check
---

# task/smoke-run-cli

## Purpose
Add the strictly CLI-only `run` subcommand (bounded parallel smoke orchestrator with ephemeral `--port 0` servers, canonical `--run-dir` unique destinations, hard-link/FIFO-safe logs, physical-core `LP_NUM_THREADS` capping, and fail-fast `CANCELLED` diagnostics) onto `dev/smoke_run.py` and its subreaper-supervised test suite (`dev/smoke_run_test.py`) as the second vertical child of `slice/s-parallel-smoke-runs` (depends on `U-AUGHHFAHSAW4XF5H`).

## Scope
In:
- `dev/smoke_run.py` (`run` subcommand): upfront validation (normalizing `ValueError`/`OverflowError`/`re.error`/`MemoryError` — including Python 3.13 digit-limit `ValueError` inside `_opt_re` — to exit `2` with zero disk writes), canonicalized `--run-dir` + unique derived filenames (`<slug>.log`, `<slug>.state`, `<slug>.server.log`), `O_NOFOLLOW`/`S_ISREG`/`st_nlink == 1` log open & read, ephemeral server `--port 0` readiness + post-client liveness, physical-core `LP_NUM_THREADS` capping, bounded parallel execution (`1..1024`), fail-fast sibling cancellation under neutral `CANCELLED` headers preserving exact triggering exit codes, full-log regex checks, and confirmed `ECHILD` subreaper drain.
- `dev/smoke_run_test.py`: uses lightweight in-process `PR_SET_CHILD_SUBREAPER` + `SIGCHLD=SIG_DFL` isolation and per-test `tempfile.TemporaryDirectory()` directories per `D-RQ22FRPXTSJNXIVN`, wired into `mise-tasks/check/static` via `PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning`.
Out: `xvfb` subcommand foundation (`U-AUGHHFAHSAW4XF5H`), wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (`U-5YEEU4OHUMOFNAMA`), public Python library API, any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Second vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) to merge onto `main`.
- Reference branch `smoke-py-cli` (`ee54dff6`, preserved read-only) holds prior `run` implementation where 8/9 findings were already resolved by `astra` Verification Pass 1 (`01MB071C86ZZS1NM0CVC10KSAN.10.md`); only `_opt_re` `ValueError` normalization and uniform supervisor adoption remained.

## Next
Wait for `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) to merge onto `main`, then branch and add the `run` subcommand and `dev/smoke_run_test.py`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
