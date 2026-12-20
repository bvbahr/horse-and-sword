---
date: 2026-12-20
read_if:
  - you need a process to act on SIGINT or SIGTERM
refs:
  - server/c/signals.c
---

# L-JOLDRMHL2B3IRPG2 Correctness (library): pomar's std cannot catch a signal; a small C file through its FFI can

## Observation
pomar 0.1.2's std has no way to catch a signal. A 20-line C file brought in through `#c_source` and `#link`, setting a `sig_atomic_t` flag, did it on Linux and builds under MSVC.

## Why it matters
pomar's FFI is enough for SIGINT and SIGTERM, so a clean shutdown needs no wrapper process. On Windows only Ctrl+C is caught that way.
