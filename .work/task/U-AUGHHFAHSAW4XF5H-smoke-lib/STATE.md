---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/smoke-lib.sh provides tested single-process helpers (caught-signal deferral smoke_defer_signals/smoke_restore_signals, smoke_pid_alive, smoke_stop_pid, smoke_wait_for_text, smoke_server_port) with zero parallel scheduler symbols
  - dev/smoke-lib-test.sh wired into mise-tasks/check/static passes with zero procps/ps dependency on Linux, verifying all smoke-lib helpers and deferred SIGTERM/SIGINT handling cleanly
---

# task/smoke-lib

## Purpose
Land the reusable smoke shell library (`dev/smoke-lib.sh`) and its dedicated `check:static` unit test suite (`dev/smoke-lib-test.sh`, sections 1–4 only) as the standalone first vertical step of `slice/s-parallel-smoke-runs` (support unblocking `U-4MLO2YODSWDTYEVM`).

## Scope
In:
- `dev/smoke-lib.sh`: ONLY shared single-process helpers (`smoke_defer_signals`/`smoke_restore_signals`, `smoke_pid_alive`, `smoke_stop_pid`, `smoke_wait_for_text`, `smoke_server_port`) — no parallel worker-group scheduler.
- `dev/smoke-lib-test.sh` (sections 1–4 covering `smoke_pid_alive`, `smoke_stop_pid`, `smoke_wait_for_text`, `smoke_server_port`, and deferred `SIGTERM`/`SIGINT` handling with zero `ps` dependency on Linux) wired into `mise-tasks/check/static`.
Out: `dev/smoke-xvfb.sh` and Xvfb/X11/lock tests (split into sibling `U-ZBK3WLDPWWG4YTPH`, `task/smoke-xvfb-wrapper`); `dev/smoke-resume.sh` and `mise-tasks/smoke` (sibling `U-5YEEU4OHUMOFNAMA`, `task/smoke-part-isolation`); parallel scheduler (`U-CGFXSYZ5GKIPSL2W`); any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- First vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`).
- Split cleanly from Xvfb wrapper + X11 auth tests (`U-ZBK3WLDPWWG4YTPH`) after `astra` Verification Pass 1 on reference branch `smoke-xvfb-and-lib` (`f1aae79e`) verified `dev/smoke-lib.sh` and sections 1–4 with 0 findings while flagging cookie-on-argv in the newly added X11 auth probe.
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency on Linux (`debian:trixie-slim` CI), and Ubuntu 24.04 portable.


## Next
Launch Slot 2 coder worker in worktree `/scratch/agent1/horse-and-sword/smoke-lib` to land `dev/smoke-lib.sh`, `dev/smoke-lib-test.sh` (sections 1–4), and `mise-tasks/check/static`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
