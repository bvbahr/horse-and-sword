---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - smoke_run_parallel in dev/smoke-lib.sh validates SMOKE_JOBS (1..1024 before arithmetic), caps LP_NUM_THREADS to physical-core share, checks completion count before exit 0, and preserves every part's nonempty diagnostic log on fail-fast (PASS, FAIL, and neutral CANCELLED headers for interrupted siblings without changing the triggering exit code)
  - mise run smoke runs all 10 existing parts in parallel through smoke_run_parallel in under 90 s on quiet gpc21, with the same exit code when any part fails and zero orphaned process groups on exit, failure, or INT/TERM
---

# task/smoke-parallel-scheduler

## Purpose
Add bounded parallel process-group execution (smoke_run_parallel) with pre-arithmetic SMOKE_JOBS bounds, Mesa LP_NUM_THREADS physical-core capping, and full PASS/FAIL/CANCELLED diagnostic preservation to mise run smoke so all 10 parts finish in under 90 s on quiet gpc21. Second vertical step of slice/s-parallel-smoke-runs (depends on task/smoke-isolation-and-xvfb).

## Scope
In:
- `dev/smoke-lib.sh`: bounded parallel worker-group scheduler (`smoke_run_parallel`, `smoke_resolve_jobs`, `smoke_llvmpipe_threads`, `smoke_stop_group`, `smoke_stop_active_groups`, `_smoke_reap_pid`), pre-arithmetic `SMOKE_JOBS` validation (`1..1024`), completion guard, and full fail-fast diagnostic preservation (`PASS`, `FAIL`, plus neutral `CANCELLED` headers printing nonempty interrupted-sibling logs without altering the triggering exit code).
- `dev/smoke-lib-test.sh`: parallel scheduler unit tests (bounds/overflow, `LP_NUM_THREADS`, fail-fast simultaneous failures, interrupted-sibling `CANCELLED` diagnostic preservation without misleading `FAIL` header, `set -u` `${done_pid:-}` fallback, deferred-signal cleanup).
- `mise-tasks/smoke`: dispatch the 10 isolated parts longest-first through `smoke_run_parallel` with `SMOKE_JOBS` and physical-core `LP_NUM_THREADS` capping.
Out: Changes to `dev/smoke-xvfb.sh` or `dev/smoke-resume.sh` already landed by `U-AUGHHFAHSAW4XF5H`; any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Third vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-and-lib`) and `U-5YEEU4OHUMOFNAMA` (`task/smoke-part-isolation`) to merge onto `main` first.
- Quiet-host `< 90 s` acceptance gate on `gpc21` must be measured empirically when `gpc21` is quiet (no extrapolating from loaded-host runs).
- Reference branch `parallel-smoke-runs` (`ce244617`) holds the prior scheduler implementation; this task resolves the remaining `astra` Verification Pass 1 Medium finding on nonempty interrupted-sibling logs (`CANCELLED` header + test `5c`).


## Next
Wait for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-and-lib`) and `U-5YEEU4OHUMOFNAMA` (`task/smoke-part-isolation`) to merge onto `main`, then branch and ship the parallel scheduler with `CANCELLED` interrupted-sibling diagnostic preservation and quiet-host `< 90 s` verification.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
