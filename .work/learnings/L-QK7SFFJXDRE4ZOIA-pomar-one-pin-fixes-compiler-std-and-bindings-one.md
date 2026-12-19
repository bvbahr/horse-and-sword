---
date: 2026-12-19
read_if:
  - you change the toolchain pin, the check gate or the build tasks
  - you judge pomar's toolchain dimension
refs:
  - mise.toml
---

# L-QK7SFFJXDRE4ZOIA pomar: one pin fixes compiler, std and bindings; one binary is the whole gate

## Observation
Language. A pomar release archive carries the compiler, std and the SDL3, OpenGL and stb bindings for linux x64/arm64, macOS and Windows x64, so the one pin in mise.toml (digests in mise.lock) fixes all of them together; there is no package manager or build file, a program is a folder. The same binary type-checks the whole project (`pomar check .`, which also gates any new top-level folder), checks formatting and runs tests, so the gate (mise.toml) adds only the licence and shell lints (`check:static`) and dp's record check (`check:records`). There is no incremental build: every build compiles the whole program, and only `#c_source` objects are cached (pomarlang doc/architecture.md, section 11). On Windows the default C compiler is MSVC; `--cc` picks another, and `--target windows-x64` through zig cc is documented but untried.

## Why it matters
Counts for pomar in the evaluation's toolchain dimension; the missing incremental build matters only if whole-program rebuilds grow slow at game scale, which the spikes must measure.
