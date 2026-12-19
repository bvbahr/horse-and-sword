---
status: accepted
date: 2026-12-19
read_if:
  - you are choosing a graphics API or binding, or writing the render spikes
refs:
---

# D-QW32LQPJMJ5U6ITM OpenGL is M0's graphics API

## Context
Review of the M0 plan, 2026-12-19. pomar has no Vulkan binding, while a GL binding (vendor/gl) is proven in darg. deb19 and gpc21 both run GL.

## Decision
M0 uses OpenGL as its graphics API.

## Why
A proven binding keeps the render spike about the budget and not about writing a binding. The missing Vulkan binding counts against pomar only if this game needs Vulkan within M0, and it does not while OpenGL suffices, so it costs nothing in the evaluation.

## Consequences
The API is revisited at the M0 exit. Render results are GL numbers.
