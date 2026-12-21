---
status: accepted
date: 2026-12-19
read_if:
  - you are choosing a graphics API or binding, or writing the render spikes
refs:
---

# D-QW32LQPJMJ5U6ITM OpenGL is the graphics API

## Context
Review of the M0 plan, 2026-12-19. pomar has no Vulkan binding, while a GL binding (vendor/gl, shipped in the pomar archive) is proven in darg-pomar. gpc21 runs GL, and the render gate was measured there; no render bench has run on deb19. The owner kept OpenGL after the M0 exit, on 2026-12-21 (audit sheet drive-calls/2026-12-20b).

## Decision
The game uses OpenGL as its graphics API.

## Why
A proven binding keeps the render spike about the budget and not about writing a binding. The missing Vulkan binding counts against pomar only if this game needs Vulkan within M0, and it does not while OpenGL suffices, so it costs nothing in the evaluation. The render gate then passed with wide headroom, so no result argues for writing a Vulkan binding.

## Consequences
Render results are GL numbers. The renderer has run on Windows with a software driver only (L-P4LSXLG2Z6JWSG7D); a real Windows GPU driver is checked by play in B-665L75EVPCBA3PMO.
