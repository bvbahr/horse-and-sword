---
status: accepted
date: 2026-12-28
read_if:
  - you change mise-tasks/smoke, dev/smoke-resume.sh, or how smoke allocates Xvfb displays, ephemeral ports, or parallel process groups
refs:
  - mise-tasks/smoke
  - dev/smoke-resume.sh
  - mise.toml
---

# D-I6WPQ446W2MWBGAS Use Python 3.13 stdlib process groups for parallel smoke execution instead of Bash trap-eval deferral

## Context
Running the independent parts of `mise run smoke` in parallel requires atomic `Xvfb -displayfd` allocation, private `xauth` cookies passed without argv/log exposure, ephemeral `--port 0` server readiness parsing, bounded concurrency, fail-fast sibling cancellation preserving nonempty diagnostic logs, and zero-orphan process-group cleanup across normal exit, failure, `SIGINT`, and `SIGTERM` on minimal Linux containers without `procps`/`ps`.

## Decision
Implement the parallel smoke runner and isolated `Xvfb` lifecycle in Python 3.13 stdlib (`dev/smoke_run.py` + `dev/smoke_run_test.py`), keeping `mise-tasks/smoke` and `dev/smoke-resume.sh` thin wrappers around it rather than maintaining a Bash trap-eval signal-deferral library.

## Why
A pure Bash implementation (`trap -p`, `eval`-replayed traps, `coproc` displayfd reads, subshell `$$` vs `$BASHPID`, `$?` propagation inside manually re-evaluated `EXIT` traps, and missing `ps` on `debian:trixie-slim`) hit recurring subtle shell semantics bugs across review rounds. Python 3.13 is already pinned across Linux, macOS, and Windows in `mise.toml` with zero external packages needed, and its standard library provides `subprocess.Popen(..., pass_fds=..., start_new_session=True)`, `os.killpg`, stdin-piped `xauth`, `secrets`, `socket`, `tempfile`, and `ThreadPoolExecutor` directly. Alternatives rejected: continuing to patch Bash trap-eval deferral (high ongoing maintenance and review cost) or adding a new compiled Pomar utility for a Linux-only smoke driver (unnecessary C FFI for signal/process-group plumbing already native in stdlib Python).

## Consequences
Smoke concurrency, `Xvfb` isolation, ephemeral port waits, and process-group teardown live in one small stdlib Python module tested under `mise-tasks/check/static`. Any helper or test run inside `mise run smoke` must stay within Python 3.13 stdlib with no third-party packages and no `ps` dependency, while `mise-tasks/smoke` and `dev/smoke-resume.sh` remain `shellcheck -x` clean.
