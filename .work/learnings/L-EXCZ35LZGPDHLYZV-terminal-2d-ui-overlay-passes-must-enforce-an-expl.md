---
date: 2026-12-20
read_if:
  - you are adding or changing 2D overlay rendering after 3D post-processing, GL depth/cull/scissor state, or Play-mode mouse/wheel input handling
refs:
  - client/render.pmr
  - client/ui/draw.pmr
  - client/stage.pmr
  - client/main.pmr
---

# L-EXCZ35LZGPDHLYZV Terminal 2D UI overlay passes must enforce an explicit GL pass-boundary state contract and own Play-mode mouse input

## Observation
During the ui-layout-spike review, disabling GL_DEPTH_TEST and GL_CULL_FACE in the post-process 2D UI overlay without restoring them left subsequent frames' directional shadow-map pass and 3D geometry pass running without depth testing or back-face culling. Frame 0 screenshots looked correct while Frame 1+ silently diverged from baseline and skewed comparative benchmarks. In Play mode, reading gameplay controls without checking UI pointer ownership also allowed UI clicks and scroll-wheel gestures to simultaneously trigger melee strikes, held mouse-button guards, camera zoom, and cursor-aimed March orders.

## Why it matters
Any terminal 2D pass sharing the main OpenGL context must restore exit state and pair with explicit 3D pass-entry setup in client/render.pmr, verified by multi-frame pixel-identity checks rather than Frame 0 captures alone. Interactive overlays must resolve mouse ownership in stage::Moment.ui_owns_mouse before gameplay controls act on clicks, held mouse buttons, or wheel deltas.
