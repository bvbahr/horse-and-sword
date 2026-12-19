---
date: 2026-12-19
read_if:
  - you write rendering code or measure GL call overhead
  - you judge pomar's FFI dimension
refs:
  - client/main.pmr
---

# L-PKBEUB4WWSWITTC4 OpenGL via pomar's SDL3 binding works headless; every GL call is unsafe and lazily resolved

## Observation
Language and library. The binding's GL window asks for 4.6 core and falls back to 3.3; with no GPU it got 4.5 core on Mesa llvmpipe, under xvfb on Linux and through Mesa's opengl32.dll on the Windows runner. Every raw GL call needs `#unsafe` and goes through a generated wrapper that looks the function up on first call; the per-call cost is not measured yet.

## Why it matters
The render spikes must measure that wrapper's cost under real draw-call counts before blaming or clearing it.
