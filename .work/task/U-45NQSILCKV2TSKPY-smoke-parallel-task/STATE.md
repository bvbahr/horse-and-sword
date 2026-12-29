---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - mise run smoke runs all 10 existing smoke parts (including dev/smoke-resume.sh with SMOKE_RESUME_PARENT inside its private run_dir) in parallel through dev/smoke_run.py in under 90 s on quiet gpc21
  - mise run smoke preserves every assertion, exact failure exit codes (including exit 1 for render_gate_melee and render_gate_strike client failures), strict pre-disk-write CLI/SMOKE_JOBS validation (exit 2), shellcheck/REUSE cleanliness, zero newline path corruption, and zero orphaned process groups or leftover directories on exit, failure, INT/TERM, or forced cancellation of a TERM-resistant child
---

# task/smoke-parallel-task

## Purpose
Wire all 10 existing smoke parts into `mise-tasks/smoke` in parallel through `dev/smoke_run.py` (passing `SMOKE_RESUME_PARENT="$run_dir"` to `dev/smoke-resume.sh` so outer cleanup removes nested resume artifacts even on forced `SIGKILL`), verify forced TERM-resistant cancellation cleanup, and verify quiet-host `< 90 s` wall-clock completion on `gpc21`. Final vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), depends on `U-5YEEU4OHUMOFNAMA` (`task/smoke-resume-isolation`).

## Scope
In:
- `mise-tasks/smoke`: pre-disk-write CLI/`SMOKE_JOBS` validation (`exit 2`, including when invoked via `mise run smoke` by running `mise-tasks/build/server` and `mise-tasks/build/client` inside `mise-tasks/smoke` only after CLI/`SMOKE_JOBS`/path validation passes instead of `#MISE depends`), direct signal-safe `toolchain/env.sh` sourcing + newline path guard, longest-first 10-part JSON manifest passing `SMOKE_RESUME_PARENT` inside `$run_dir` to `smoke-resume`, `--port 0` and isolated keys/logs/`XDG_STATE_HOME` under `$run_dir`, exact original assertions and failure exit codes (`1` for `render_gate_melee`/`render_gate_strike` and `server_fail_exit_code: 1` for `render_gate_join`), and signal-safe build/runner spawn/wait/cleanup.
- `dev/smoke_run.py`: surgical manifest additions within parent `U-JG4XRI7AJ2KUDN3A`'s scope — optional server-only `server_fail_exit_code` (`1..255`) for server-side failure exit-code parity, and explicit `{"port_template": "..."}` entries in `client_cmd` (replacing blind `{port}` substitution across all string args so paths containing literal `{port}` are never rewritten).
- `dev/smoke_run_test.py`: CLI validation (direct and via `mise run smoke`), 10-part E2E isolation/argv/hosting/`LP_NUM_THREADS`/`{port}`-in-`HAS_BUILD`/exit-code/signal tests (including `render_gate_join` server-exit-23 -> 1 parity), early/spawn-window signal tests, and a forced-cancellation test with a TERM-resistant `smoke-resume` stub proving `>= 2.0 s` post-readiness elapsed time, zero descendants, and zero leftover `$HAS_OUT` directories.
- Quiet-host `< 90.0 s` empirical measurement of `mise run smoke` on `gpc21` (`loadavg < 1.5`).
Out: `dev/smoke-resume.sh` (landed by `U-5YEEU4OHUMOFNAMA`), any `.pmr`, `.c`, `.json`, or `.work/` edits; weakening or removing any existing smoke scenario or assertion.

## Context & constraints
- Final vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`); waits for `U-5YEEU4OHUMOFNAMA` (`task/smoke-resume-isolation`) to merge onto `main`.
- Quiet-host `< 90.0 s` acceptance gate on `gpc21` must be measured empirically when `gpc21` is quiet (`loadavg < 1.5`); never extrapolate from loaded-host runs.
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency (`debian:trixie-slim` CI).

## Next
Ready to close after post-merge verification and harvest.

## Evidence
- Branch `smoke-parallel-task` (`a2df4cfd` + Fix Round 1 `a748e91b`) merged `--no-ff` onto `main` at `ceb6e749` (`dev/smoke_run.py`, `dev/smoke_run_test.py`, `mise-tasks/smoke`; zero `.work/` edits on branch).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) Verification Pass 1 on `a748e91b`: **APPROVE** (`0H / 0M / 1L`; all 5 Round 1 findings resolved, Criterion 2 PASS, Criterion 1 functional PASS pending lead quiet-host gate).
- Quiet-host empirical `< 90.0 s` gate on `gpc21` (branch `a748e91b`, pre-run 1-min loadavg `0.76 < 1.5`, disproving bound `>= 90.0 s` or nonzero exit or leftover dirs/procs): `mise run smoke` **PASS 10/10 parts in `75.31 s`**, exit `0`, zero leftover `$HAS_BUILD/tmp/smoke-*` directories or orphan processes (`smoke-parallel-quiet.log`).
- Post-merge gates on `main` (`ceb6e749`, `post-merge-smoke-parallel.log`):
  - `mise run check` PASS (`251.43 s`, including `5` `smoke_test_harness_test.py` + `8` `smoke_xvfb_test.py` + `21` `smoke_run_test.py` = `34/34` Python smoke tests).
  - `PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=error python3 -m unittest -v dev/smoke_run_test.py` (`21/21` PASS, `85.94 s`) and `PYTHONOPTIMIZE=1` (`21/21` PASS, `126.92 s`), covering pre-disk-write CLI/`SMOKE_JOBS` validation (direct and via `mise run smoke`), 10-part E2E isolation/argv/hosting/`LP_NUM_THREADS`/`{port}`-in-`HAS_BUILD`/exit-code/signal parity (`render_gate_join` server exit `23 -> 1`), and TERM-resistant `smoke-resume` forced cancellation (`>= 2.0 s` post-readiness grace, zero descendants/dirs).
  - `shellcheck -x mise-tasks/smoke dev/smoke-resume.sh` PASS, `reuse lint --quiet` PASS, `dp check` PASS (`ok (1 root)`), zero `__pycache__` directories.
  - Post-merge timed `mise run smoke` on merged `main` (`ceb6e749`, pre-run loadavg `3.64`): **PASS 10/10 parts in `79.58 s` (`< 90.0 s`)**, exit `0`, zero leftover `$HAS_BUILD/tmp/smoke-*` directories.

## Harvest
- [x] learning: recorded `L-VNSLKVF6SPBLG56B` (defer mise build dependencies inside tasks guaranteeing strict pre-disk-write CLI/env validation).
- [x] backlog: grouped `astra` Verification Pass 1 Low (`dev/smoke_run.py` treating explicit JSON `null` for `server_fail_exit_code`/`fail_exit_code` as omission) as a note on `B-6VX7SUBR4IPCL473`.
