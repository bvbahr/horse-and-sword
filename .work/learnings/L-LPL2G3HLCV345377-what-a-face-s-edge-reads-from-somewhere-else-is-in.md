---
date: 2026-12-24
read_if:
  - you pass a place from a vertex shader to a fragment shader that looks something up there
  - single wrong pixels show on outlines, or two builds differ only there
refs:
  - client/shaders.pmr
---

# L-LPL2G3HLCV345377 What a face's edge reads from somewhere else is interpolated within the covered sample

## Observation
With several samples a pixel, a sample at a face's edge may be covered while the pixel's middle lies off the face. What is interpolated is then carried on along the face to that middle, and on a face seen side-on that is metres away. The shadow map was read there: pixels on outlines were up to 154 of 255 off, thin dark lines ran along the crests of the ground, and the picture depended on bodies out of view. `centroid` on both ends of the variable mends it.

`world` and `local_pos` are still carried on so. They feed the lamps, the haze and the patterns of surfaces, where nobody has seen a wrong pixel.

## Why it matters
`centroid` must stay off whatever `fwidth` or `dFdx` is taken of. A new variable that looks something up needs it, and no check says so.
