---
date: 2026-12-29
read_if:
  - writing or editing Bash smoke wrappers with INT/TERM traps, setsid children, or toolchain/env.sh sourcing
refs:
  - dev/smoke-resume.sh#on_signal
  - dev/smoke-resume.sh#resolve_physical_dir
---

# L-RS62HVYIYGK43INE Defer trap exit across async Bash spawns and shield env subshells

## Observation
In Bash wrappers that install `INT`/`TERM` traps, a signal delivered between launching an asynchronous command and recording `$!` runs the trap before the child PID is tracked, allowing a `setsid` server or runner to escape `EXIT` cleanup. Similarly, a process-group signal during `toolchain/env.sh` sourcing can kill the unshielded `checkout_key` subshell before it reaps its `sha256sum`/`cut` pipeline grandchildren, and line-delimited subshell handoffs truncate or shift paths if a symlink resolves to a physical directory containing an embedded or trailing newline.

## Why it matters
Any Bash smoke wrapper that spawns background children or sources `toolchain/env.sh` under `INT`/`TERM` traps must defer trap-triggered exit across launch and PID registration, shield helper subshells from signals while checking physical paths with a trailing-sentinel guard before line-delimited reads, and verify cleanup under both single-process and process-group early signals. This stops mattering only for wrappers that delegate all process spawning and environment resolution to a compiled or Python supervisor without Bash signal traps.
