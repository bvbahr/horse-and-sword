---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Every server started by mise run smoke and dev/smoke-resume.sh binds an ephemeral port (--port 0) and isolates XDG_STATE_HOME, key files, and temporary outputs per part under $HAS_OUT so concurrent worktrees and runs never collide
  - dev/smoke-xvfb.sh allocates isolated Xvfb displays atomically via Xvfb -displayfd with private MIT-MAGIC-COOKIE-1 auth and signal-deferred cleanup, verified by shell unit tests wired into mise-tasks/check/static
  - mise run smoke runs all 10 existing parts with the same checks, exact failure exit codes (including exit 1 for render_gate_melee and render_gate_strike client failures), and zero orphaned Xvfb/server/client processes on normal exit, failure, or INT/TERM
---

# task/smoke-isolation-and-xvfb

## Purpose
Eliminate cross-worktree and per-part collisions in mise run smoke and dev/smoke-resume.sh with ephemeral server ports (--port 0), isolated XDG_STATE_HOME/keys/outputs under $HAS_OUT, and a race-free Xvfb -displayfd wrapper with signal-deferred cleanup. First vertical step of slice/s-parallel-smoke-runs (support unblocking U-4MLO2YODSWDTYEVM).

## Scope
In:
- `dev/smoke-lib.sh`: ONLY the shared single-process helpers (caught-signal deferral `smoke_defer_signals`/`smoke_restore_signals`, `smoke_pid_alive`, `smoke_stop_pid`, `smoke_wait_for_text`, `smoke_server_port`) — no parallel worker-group scheduler.
- `dev/smoke-xvfb.sh`: race-free `Xvfb -displayfd` wrapper over `coproc` with pre-seeded private `MIT-MAGIC-COOKIE-1` auth and signal-deferred cleanup.
- `dev/smoke-resume.sh`: per-run `$HAS_OUT` isolation (`SMOKE_RESUME_DIR` / `mktemp -d`), isolated `XDG_STATE_HOME`, ephemeral `--port 0`, `smoke-xvfb.sh`, and signal-deferred launch/cleanup.
- `mise-tasks/smoke`: sequential execution of all 10 existing parts using `--port 0`, `smoke-xvfb.sh`, per-part isolated `XDG_STATE_HOME`/keys/logs under `$HAS_OUT`, exact original failure exit codes (including exit `1` for `render_gate_melee`/`render_gate_strike` client failures), and signal-deferred cleanup.
- `dev/smoke-lib-test.sh` (tests covering signal deferral, process/port/log helpers, and `smoke-xvfb.sh` concurrency/cleanup) wired into `mise-tasks/check/static`.
Out: Parallel worker-group scheduling (`smoke_run_parallel`, `SMOKE_JOBS`, `LP_NUM_THREADS` capping — owned by sibling `U-CGFXSYZ5GKIPSL2W`); any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- First vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`).
- Reference implementation already verified by `astra` on branch `parallel-smoke-runs` (`ce244617`, zero findings in `smoke-xvfb.sh`, `smoke-resume.sh`, signal deferral, ephemeral ports, or per-part isolation).
- Must stay `shellcheck -x` clean, `reuse lint` clean, and Ubuntu 24.04 portable.


## Next
Launch coder worker in worktree `/scratch/agent1/horse-and-sword/smoke-isolation-and-xvfb` to ship race-free `Xvfb -displayfd`, ephemeral `--port 0`, per-part `$HAS_OUT`/`XDG_STATE_HOME` isolation, and signal-deferred cleanup.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
