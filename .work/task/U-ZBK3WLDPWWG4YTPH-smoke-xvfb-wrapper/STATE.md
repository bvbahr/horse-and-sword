---
phase: finalize
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - dev/smoke-xvfb.sh allocates isolated Xvfb displays atomically via Xvfb -displayfd over coproc in an exclusive 0700 private subdir with private MIT-MAGIC-COOKIE-1 auth, interruptible background xauth under deferred signals, and zero-orphan cleanup on normal exit, failure, SIGINT, or SIGTERM
  - dev/smoke-xvfb-test.sh wired into mise-tasks/check/static passes with zero procps/ps dependency on Linux, verifying symlink/shared-dir isolation, PID-verified fd-safe lock ownership (O_NOFOLLOW|O_NONBLOCK+fstat), and live X11 server auth acceptance/rejection passing cookies strictly over stdin with redacted failure diagnostics
---

# task/smoke-xvfb-wrapper

## Purpose
Land the race-free `Xvfb -displayfd` wrapper (`dev/smoke-xvfb.sh`) and its dedicated `check:static` test suite (`dev/smoke-xvfb-test.sh`, keeping Xvfb/lock/X11-auth testing cleanly separated from `dev/smoke-lib-test.sh` and passing test cookies strictly over stdin) as the second vertical step of `slice/s-parallel-smoke-runs` (depends on `U-AUGHHFAHSAW4XF5H`).

## Scope
In:
- `dev/smoke-xvfb.sh`: race-free `Xvfb -displayfd` wrapper over `coproc` with exclusive `0700` private subdir (`chmod u=rwx,go=,ug-s`), private `MIT-MAGIC-COOKIE-1` auth, interruptible `run_xauth()` under deferred signals, and zero-orphan cleanup.
- `dev/smoke-xvfb-test.sh`: dedicated shell test suite covering fd-safe `owned_lock_identity` (`O_RDONLY|O_NOFOLLOW|O_NONBLOCK` + `fstat`, FIFO/symlink/stale/oversized unit tests), single display with pre-existing symlink isolation, live X11 server auth acceptance/rejection with cookies passed strictly over stdin and redacted failure messages, 4x concurrent displays, 2x concurrent shared `--dir`, SIGTERM/SIGINT teardown, and stalled `xauth` teardown — with zero `ps` dependency on Linux (`python3` + `perl-base` fallback).
- `mise-tasks/check/static`: wire `dev/smoke-xvfb-test.sh`.
Out: `dev/smoke-lib.sh` and `dev/smoke-lib-test.sh` (landed by `U-AUGHHFAHSAW4XF5H`); `dev/smoke-resume.sh` and `mise-tasks/smoke` (`U-5YEEU4OHUMOFNAMA`); parallel scheduler (`U-CGFXSYZ5GKIPSL2W`); any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Second vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for sibling `U-AUGHHFAHSAW4XF5H` (`task/smoke-lib`) to merge onto `main`.
- Reference `dev/smoke-xvfb.sh` verified with 0 findings on `smoke-xvfb-and-lib` (`f1aae79e`); test suite must pass live X11 cookies via stdin (never argv) across helper and interpreter boundaries and never print raw cookies in diagnostics.
- Must stay `shellcheck -x` clean, `reuse lint` clean, zero `ps` dependency on Linux (`debian:trixie-slim` CI), and Ubuntu 24.04 portable.


## Next
Wait for sibling `U-AUGHHFAHSAW4XF5H` (`task/smoke-lib`) to merge onto `main`, then branch and land `dev/smoke-xvfb.sh`, `dev/smoke-xvfb-test.sh` (stdin-only cookies + redacted diagnostics), and `mise-tasks/check/static`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
