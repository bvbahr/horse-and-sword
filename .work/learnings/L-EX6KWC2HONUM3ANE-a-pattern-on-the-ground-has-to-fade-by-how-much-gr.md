---
date: 2026-12-31
read_if:
  - you draw a noise or a pattern on the ground, or chase a flicker that shows at a slant
refs:
  - client/shaders.pmr#seen
---

# L-EX6KWC2HONUM3ANE A pattern on the ground has to fade by how much ground a pixel covers, not by distance

## Observation
The first try of the gritty ground's relief faded its patterns by distance alone, and shimmered at a slant and in a gallop. At a slant a pixel is far longer on the ground than it is wide, so a cell that is large enough across the view is already smaller than a pixel along it, near the eye as well as far off. `seen` in client/shaders.pmr now fades each noise by its cells per pixel, with the pixel taken as the longer of its two ways on the ground, and the finer the noise the sooner it goes. With the camera's own movement taken out, the ground then changes from frame to frame little more than the smooth green before it did (1.54 levels of 255 against 1.50 at 2 to 4 m in a walk, 1.74 against 1.53 at 4 to 8 m in a gallop), and less than it further out.

## Why it matters
A distance that is right for one height of the eye is wrong for the next: the commander's camera, the rider and the man on foot see the same metre at quite different slants. Judge it in motion with the camera's movement taken out, since a still shows none of it.
