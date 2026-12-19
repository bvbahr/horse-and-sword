---
date: 2026-12-19
read_if:
  - you time GPU work with a query
  - you read a render bench's GPU figure
refs:
  - client/render.pmr
---

# L-6JUZWPG7GIBFD742 Correctness (our design): without a glFlush after each frame the GPU timer query spans the CPU's next frame

## Observation
Our design. GL may hold submitted commands until something flushes them, and an offscreen surface's swap need not. Without our flush, the TIME_ELAPSED query also spanned the CPU's next frame: 1.26 ms reported against 0.18 ms of real GPU work.

## Why it matters
A GPU figure that looks plausible can be mostly CPU time; the flush is part of the measurement.
