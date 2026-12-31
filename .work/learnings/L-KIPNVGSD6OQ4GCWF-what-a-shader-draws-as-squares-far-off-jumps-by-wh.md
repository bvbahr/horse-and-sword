---
date: 2026-12-31
read_if:
  - you draw steps, squares or a skyline inside a shader, or a far edge crawls when the camera turns
refs:
  - client/shaders.pmr#squares_at
---

# L-KIPNVGSD6OQ4GCWF What a shader draws as squares far off jumps by whole pixels in a slow turn unless its edges are blended

## Observation
The treetops round the horizon were hard steps, a tree about two pixels wide at 720p. In a slow turn each step held its place and then jumped a whole pixel. Multisampling does not help: it smooths the edges of triangles, not steps that a shader draws inside one. Blending each top into the next over the width of a pixel, and setting all to their mean height where a tree is narrower than one, halved what the strip moves from frame to frame (0.110 to 0.053 of a level in a turn of a third of a pixel a frame). The squares of the ground are blended over a pixel in the same way (`squares_at`).

## Why it matters
Our look is made of squares, so the temptation is to leave their edges hard. Near by that is right; where a square is only a few pixels wide the edge has to be as soft as a pixel, and below one pixel the pattern has to become its own mean.
