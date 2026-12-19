---
date: 2026-12-19
read_if:
  - you run a render bench or the client on a headless host
  - you judge pomar's toolchain or FFI dimensions
refs:
  - client/main.pmr
---

# L-KHQHNS7XFNZXOZKE Toolchain (library): SDL3's offscreen video driver gives a GL 4.6 context on the NVIDIA GPU through EGL, so render benches run on a host with no display

## Observation
Library (SDL3). With the offscreen video driver the binding opens a GL 4.6 core context on the GPU itself, not on Mesa's llvmpipe, with no X server or display.

## Why it matters
Render figures on a GPU host need no desktop session; an offscreen surface holds no present or compositor cost, so a window adds some.
