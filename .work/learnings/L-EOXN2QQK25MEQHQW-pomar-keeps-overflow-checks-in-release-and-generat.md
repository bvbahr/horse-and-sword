---
date: 2026-12-19
read_if:
  - you rely on cross-platform determinism or compare builds
  - you judge pomar's correctness or performance dimensions
refs:
  - mise.toml
---

# L-EOXN2QQK25MEQHQW pomar keeps overflow checks in release and generates identical C; build times of the empty skeleton

## Observation
Language. Overflow and conversion checks stay on in `--release` (`--unchecked` drops them), and 0.1.2 made parallel code generation deterministic. Windows builds with MSVC and Linux with gcc, and the CI runner has another CPU, so a sim-hash mismatch across platforms would not be pomar's alone. On gpc21 under load (not a reference measurement) the empty programs built in 0.04 s (server) and 0.08 s (client) debug, 0.53 s and 1.35 s release; checking the whole client is about 11 ms.

## Why it matters
Fast enough for the dev loop at this size; the spikes must re-measure at game scale, and a determinism failure must be traced to compiler, CPU or our code before it counts against pomar.
