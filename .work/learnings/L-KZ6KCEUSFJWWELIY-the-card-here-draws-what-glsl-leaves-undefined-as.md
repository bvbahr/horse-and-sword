---
date: 2027-01-01
read_if:
  - you write pow, smoothstep, normalize or atan in a shader
  - a friend sees black or flickering patches that do not show here
refs:
  - client/shaders.pmr
  - client/shaders_test.pmr
---

# L-KZ6KCEUSFJWWELIY The card here draws what GLSL leaves undefined as it was meant, so a picture does not prove a shader right

## Observation
GLSL 3.30 leaves `pow` of a negative base undefined, also for a power of 2, and `smoothstep` with its larger edge first. The shaders had four of the one and 52 of the other, and 116 stills by day and night came out the same after the mend, at most 2 of 255 apart: the cards here draw what the author meant. The one that did show was a base that is positive anywhere on the block, and went negative where a thin edge was sampled outside it (L-LPL2G3HLCV345377): a black pixel beside a man's hand, which nobody had reported.

## Why it matters
A picture from one's own card is no proof that a shader is right, and a friend's card may draw black patches where nothing fails. A test reads the edges of `smoothstep` where both are plain numbers. Edges that are reckoned, and every base of `pow`, are for whoever writes the line to judge, by the values that reach it at the edge of a face too.
