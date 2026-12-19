---
date: 2026-12-19
read_if:
  - you quote a client frame rate on Windows or CI
refs:
  - .github/workflows/windows.yml
---

# L-SFICYCHI5GPYPTBL Performance (library): llvmpipe draws the 5,000-agent camera path at about 34 fps in debug; a does-it-draw figure only

## Observation
Library. On the 4-vCPU runner in U-KB27BQXETOFSWKRS's run (its Evidence), llvmpipe drew the camera path at 960x540 in a debug build at about 34 fps. It was not a measurement: debug build, shared runner, software renderer. No sim timing was taken from the runner.

## Why it matters
Nobody should cite this figure as client performance; it only shows the frame path is not stalled.
