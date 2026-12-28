---
date: 2026-12-28
read_if:
  - writing or running Unix signal tests, SIGHUP handling, or spawning test subprocesses under shells or background runners
refs:
  - server/c/signals_test.c#pmr_signals_test_spawn_server
  - server/c/signals.c#pmr_signals_catch
---

# L-4SBE5QWMXID6F2XF Reset SIGHUP via C sigaction between fork and execv in Unix signal tests

## Observation
Non-interactive POSIX shells ignore `trap - HUP` when `SIGHUP` was `SIG_IGN` on entry (as under `nohup`, CI, or background task runners), so shell-launched tests cannot reliably control `SIGHUP` disposition; resetting `SIGHUP` explicitly via C `sigaction` between `fork` and `execv` makes both `SIG_DFL` and `SIG_IGN` test cases independent of the outer shell. Separately, `volatile sig_atomic_t` alone is not thread-safe once worker threads exist because Unix may deliver a caught signal on a worker thread while the main thread reads the flag; a guaranteed lock-free C11 atomic flag satisfies both async-signal-safety and cross-thread synchronization.

## Why it matters
Any automated Unix signal test in this repo should set its exact target signal dispositions in C between `fork` and `execv` rather than relying on shell `trap`, and any signal flag read across threads in a multi-threaded host must use a guaranteed lock-free C11 atomic flag. This stays true across POSIX shells and multi-threaded Unix builds.
