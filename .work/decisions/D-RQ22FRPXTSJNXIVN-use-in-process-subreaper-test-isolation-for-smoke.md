---
status: accepted
date: 2026-12-29
read_if:
  - you write or change Python smoke test harnesses, subreaper teardown tests, or mise-tasks/check/static Python invocations
refs:
  - mise-tasks/check/static
  - mise-tasks/smoke
---

# D-RQ22FRPXTSJNXIVN Use in-process subreaper test isolation for smoke CLI tests instead of a nested two-process test supervisor

## Context
Testing the Python parallel smoke CLI (`D-I6WPQ446W2MWBGAS`) requires verifying that `dev/smoke_run.py` leaves no orphaned `Xvfb` processes, detached grandchildren, or temporary directories behind on normal exit, failure, timeout, or signal teardown, without depending on `ps` (`debian:trixie-slim`). Extracting a standalone nested two-process subreaper supervisor (`U-OKDBZKFTKYZFT6DW`, `task/smoke-test-supervisor`) grew to over 2,600 lines of custom `/proc` traversal, `state_file` tracking, emergency subreaper killing, and custom `O_PATH` `rmtree_nofollow` code, and still left recurring lifecycle hazards on review: killing the child subreaper on outer timeout delegates zombie reaping to PID 1, fallback `killpg` on a reaped child's PGID risks signaling recycled groups, and root-guard tests of custom tree deletion touched real root aliases.

## Decision
Scrap `U-OKDBZKFTKYZFT6DW` (`task/smoke-test-supervisor`) and isolate Python smoke CLI tests directly in-process inside the dedicated `unittest` worker invoked by `mise-tasks/check/static` (`PR_SET_CHILD_SUBREAPER` + `SIGCHLD=SIG_DFL` on the test process itself), paired with per-test private `tempfile.TemporaryDirectory()` directories cleaned by Python 3.13's `dir_fd`-based `shutil.rmtree`.

## Why
Making the dedicated `unittest` process itself the single subreaper eliminates the nested subreaper-of-a-subreaper paradox by construction: the subreaper stays alive through every timeout and exception, owns every direct and reparented descendant until it calls `waitpid` (making PID recycling impossible before direct `SIGKILL` and reaping to confirmed `ECHILD`), only uses `killpg` on its direct child while that child is provably unreaped, and never sweeps shared `/tmp` or reinvents Python 3.13's symlink-safe `shutil.rmtree`. Alternatives rejected: continuing to patch the 1,245-line nested two-process supervisor (`smoke-test-supervisor`, unmerged branch `7a6fc78e` kept untouched for owner code-fate call) or dropping subreaper leak detection altogether (would hide orphaned `Xvfb` regressions).

## Consequences
Smoke CLI test suites stay small, stdlib-only, and free of nested-supervisor emergency-teardown complexity, while still proving zero leaked descendants to `ECHILD` and zero leaked `smoke-xvfb-*` directories on every test. Each Python smoke test suite in `mise-tasks/check/static` runs in its own dedicated `PYTHONDONTWRITEBYTECODE=1 python3 -B -W error::ResourceWarning -m unittest` process so enabling `PR_SET_CHILD_SUBREAPER` remains scoped to that test run.
