---
date: 2026-12-31
read_if:
  - you build a bench or a probe yourself to compare the speed of two versions
refs:
  - toolchain/env.sh
---

# L-ZHL2XCINVUCDAXAC A program built by hand outside the mise tasks is built with gcc and its times mislead

## Observation
Toolchain. `CC` is set by `toolchain/env.sh`, which the `mise` tasks read. A probe built with `mise exec -- pomar build` alone took the host's gcc. It showed a branch 5 % slower than main; built with clang, as the game is, both took the same time.

## Why it matters
A difference that only one compiler shows sends a coder after a cost that players never pay. Source `toolchain/env.sh` before a build whose time counts, or build through a task, and compare only programs of the same compiler.
