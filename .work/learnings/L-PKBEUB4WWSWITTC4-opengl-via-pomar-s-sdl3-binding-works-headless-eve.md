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
Language and library. The binding's GL window asks for 4.6 core and falls back to 3.3; with no GPU it got 4.5 core on Mesa 25.0.7's llvmpipe under xvfb on Linux, and 4.6 core on Mesa 26.3.2's opengl32.dll on the Windows runner (L-P4LSXLG2Z6JWSG7D). Every raw GL call needs `#unsafe` and goes through a generated wrapper that looks the function up on first call. U-KZ2BU6NYPVNDI2LD measured a whole frame's submit, wrappers included, at 0.03 ms p50 and 0.04 ms p99.

## Why it matters
The wrapper's cost is cleared at the instanced renderer's draw-call counts; a renderer with many more draw calls a frame would need to measure it again.
