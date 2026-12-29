---
phase: finalize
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
- `dev/smoke_run_test.py`: imports the shared in-process `dev/smoke_test_harness.py` (`U-MJPV2R4WPK36URPH`, `D-RQ22FRPXTSJNXIVN`) and per-test `tempfile.TemporaryDirectory()` directories, wired into `mise-tasks/check/static` via `PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning`.
Out: `xvfb` subcommand foundation (`U-AUGHHFAHSAW4XF5H`), wiring `dev/smoke-resume.sh` and `mise-tasks/smoke` (`U-5YEEU4OHUMOFNAMA`), public Python library API, any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Second vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`) to merge onto `main`.
- Reference branch `smoke-py-cli` (`ee54dff6`, preserved read-only) holds prior `run` implementation where 8/9 findings were already resolved by `astra` Verification Pass 1 (`01MB071C86ZZS1NM0CVC10KSAN.10.md`); only `_opt_re` `ValueError` normalization and uniform supervisor adoption remained.

## Next
Finalizing and closing `task/smoke-run-cli` after `--no-ff` merge onto `main` (`5b335c63`) and full post-merge gate pass; unblocks `U-5YEEU4OHUMOFNAMA` (`task/smoke-wire-parallel`).

## Evidence
- Implemented the strictly CLI-only `run` subcommand in `dev/smoke_run.py` (`a65de32a` + Fix Round 1 `50600336`) and its in-process subreaper test suite `dev/smoke_run_test.py` importing `dev/smoke_test_harness.py`, wired into `mise-tasks/check/static` (updating only the 4 `run`-absent assertions in `dev/smoke_xvfb_test.py`).
- Independent `astra` Verification Pass 1 on `50600336` (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.smoke-run-cli-review.01MB0TRWHKYVHA0GG6EQZASE9C.10.md`): **APPROVE — 0 High / 0 Medium / 0 Low** (Criteria 1 & 2 PASS; all 4 Round 1 findings resolved: executor cancel on submit/wait/emit error & broken pipe, strict UTF-8 stdin & surrogate validation, bounded chunked readiness polling with cancel/deadline precedence, and test X11 env isolation).
- Merged `--no-ff` onto `main` (`5b335c63`). Full post-merge gates passed on `5b335c63`: `mise run check` PASS (`24/24` Python tests + all Pomar checks/tests + `shellcheck -x` + `reuse lint` + `dp check`), `PYTHONWARNINGS=error::ResourceWarning` (`24/24` in `40.373 s`), `PYTHONOPTIMIZE=1` (`24/24` in `88.239 s`), zero `__pycache__/`.

## Harvest
- [x] learning: Combining `from __future__ import annotations` with `@dataclass` in a CLI script loaded via `importlib.util.spec_from_file_location` without `sys.modules` registration fails in Python 3.13 -> recorded in `L-JETARBF7HG2Z6M4I`
