---
date: 2026-12-21
read_if:
  - you add a render pass, shader or overlay drawn in play
  - a client freezes for seconds on its first frames
refs:
  - client/stage.pmr#warm_up
---

# L-7ZBFZI4MQ6T2SKDZ Mesa compiles shaders at the first draw, so the client draws one frame before it joins

## Observation
A driver may link a program and still leave most of the compiling to the first draw that uses it. With no cached shaders the first frame took 4.7 s on turd1 (Iris Xe, Mesa 25.0.7) and 2.8 to 5.7 s on llvmpipe, while NVIDIA paid 4 to 8 s at link and nothing at the draw. On llvmpipe the cache pays in full only from the second cached start.

## Why it matters
Once joined, a stall that long costs the player their seat for a while, so the client draws one unshown frame through the real path first. A pass or shader variant that the warm-up does not reach brings the stall back in play, and NVIDIA will not show it.
