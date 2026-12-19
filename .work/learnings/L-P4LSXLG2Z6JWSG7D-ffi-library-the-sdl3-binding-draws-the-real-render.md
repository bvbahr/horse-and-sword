---
date: 2026-12-19
read_if:
  - you judge pomar's FFI dimension
  - you claim the client renders on Windows
refs:
  - client/main.pmr
  - .github/workflows/windows.yml
---

# L-P4LSXLG2Z6JWSG7D FFI (library): the SDL3 binding draws the real render through Mesa's llvmpipe on a GPU-less Windows runner

## Observation
Library. With SDL3 3.2.10 and Mesa 26.3.2's opengl32.dll beside the exe, the real render, shaders and instancing included, ran as GL 4.6 core on llvmpipe, and a person looked at the shots: both armies on the field.

## Why it matters
It proves the binding and our GL code draw on Windows, not that a real Windows driver does; that stays unproven until a machine with a GPU runs it.
