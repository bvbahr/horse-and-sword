---
created: 2026-12-30
---

# B-YTDU3P4Y7KJDMZFR Turn round the shaders' smoothsteps whose larger edge comes first, which GLSL leaves undefined

## Why
At least 43 calls in `client/shaders.pmr` give `smoothstep` its larger edge first, such as `smoothstep(0.045, 0.004, px)`, to get a falling curve. GLSL 3.30 says that the result is undefined when the first edge is not the smaller one. The cards tried so far (Nvidia, and Mesa's Radeon, Intel and llvmpipe) draw the falling curve. A driver that does not, on Windows or macOS perhaps, would paint wrong surfaces on men, houses and trees, and nothing would fail.

## Done-when
- every such call reads `1.0 - smoothstep(smaller, larger, x)`, and stills are the same but for rounding
- a test in `client/shaders_test.pmr` refuses the reversed form where both edges are plain numbers

## Notes
- 2026-12-30: found in the review of the five cheap looks; older than they are.
