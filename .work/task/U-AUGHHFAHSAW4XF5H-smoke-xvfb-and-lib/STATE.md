---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/smoke-lib.sh provides tested single-process helpers (caught-signal deferral smoke_defer_signals/smoke_restore_signals, smoke_pid_alive, smoke_stop_pid, smoke_wait_for_text, smoke_server_port) with zero parallel scheduler symbols
  - dev/smoke-xvfb.sh allocates isolated Xvfb displays atomically via Xvfb -displayfd over coproc with private MIT-MAGIC-COOKIE-1 auth, interruptible background xauth under deferred signals, and zero-orphan cleanup on normal exit, failure, SIGINT, or SIGTERM
  - dev/smoke-lib-test.sh wired into mise-tasks/check/static passes with zero procps/ps dependency on Linux, verifying strict parent-child Xvfb/child ownership, socket dev:ino cleanup, and PID-verified lock ownership so unrelated stale /tmp/.X<N>-lock files on lockless -displayfd never cause false failures
---

# task/smoke-xvfb-and-lib

## Purpose
Land the reusable smoke shell library (`dev/smoke-lib.sh`), race-free `Xvfb -displayfd` wrapper (`dev/smoke-xvfb.sh`), and `check:static` shell test suite (`dev/smoke-lib-test.sh`) as a standalone first vertical step of `slice/s-parallel-smoke-runs` (support unblocking `U-4MLO2YODSWDTYEVM`).

## Scope
In:
- `dev/smoke-lib.sh`: ONLY shared single-process helpers (`smoke_defer_signals`/`smoke_restore_signals`, `smoke_pid_alive`, `smoke_stop_pid`, `smoke_wait_for_text`, `smoke_server_port`) — no parallel worker-group scheduler.
- `dev/smoke-xvfb.sh`: race-free `Xvfb -displayfd` wrapper over `coproc` with private `MIT-MAGIC-COOKIE-1` auth, interruptible `run_xauth()` under deferred signals, and zero-orphan cleanup.
- `dev/smoke-lib-test.sh` (sections 1–5 covering helpers, deferred `SIGTERM`/`SIGINT`, and `smoke-xvfb.sh` single/concurrent/stalled-`xauth`/`SIGTERM`/`SIGINT` lifecycles with PID-verified lock ownership and zero `ps` dependency on Linux) wired into `mise-tasks/check/static`.
Out: `dev/smoke-resume.sh` and `mise-tasks/smoke` (split into sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-part-isolation`); parallel worker-group scheduler (owned by sibling `U-CGFXSYZ5GKIPSL2W`); any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- First vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`).
- Narrowed from the broader isolation task after `astra` Verification Pass 1 on reference branch `smoke-isolation-and-xvfb` (`0d7e3c5b`) verified `dev/smoke-lib.sh`, `dev/smoke-xvfb.sh`, and `mise-tasks/check/static` with 0 findings and left only one test-harness Medium in `dev/smoke-lib-test.sh` (asserting cleanup on pre-existing `/tmp/.X<N>-lock` files not owned by lockless `Xvfb -displayfd`).
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency on Linux (`debian:trixie-slim` CI), and Ubuntu 24.04 portable.


## Next
Launch Slot 2 coder worker in worktree `/scratch/agent1/horse-and-sword/smoke-xvfb-and-lib` to land `dev/smoke-lib.sh`, `dev/smoke-xvfb.sh`, `dev/smoke-lib-test.sh` (with PID-verified lock ownership), and `mise-tasks/check/static`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
