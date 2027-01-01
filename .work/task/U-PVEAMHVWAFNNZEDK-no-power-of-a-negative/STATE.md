---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - No `pow` of the client's shaders has a base that can be negative with what the game ships, by its terms or by rounding
  - Of the other calls GLSL leaves undefined that the coder of `U-AHOLCBXDUVEI24CQ` named, each that the game can reach is mended, and each that it cannot is said to be so with the reason
  - Stills by day and night, near and far, are the same as main's but for rounding
---

# task/no-power-of-a-negative

## Purpose
GLSL 3.30 leaves `pow` of a negative base undefined. Four places in the block shader square a signed distance with it, in ordinary pixels of hair, arms, spear shafts and hooves. A driver that reckons it by a logarithm gives no number there, and a friend would see black or flickering patches on men and horses without anything failing.

## Scope
In: every `pow` in `client/shaders.pmr` and `client/ui/draw.pmr`; the edge cases named in `U-AHOLCBXDUVEI24CQ`, `normalize` of nothing and `atan(0, 0)`, where the game can reach them.
Out: how anything looks; derivatives after branches on flat inputs, which are undefined by the letter only.

## Context & constraints
- Stands on `steps-the-right-way-round`, which mends the same fault in `smoothstep` and touches lines near these.
- The campaign's branch has its own additions to the same file and takes main in, so lines move as little as they can.

### Origin
Found 2027-01-01 by the coder of `U-AHOLCBXDUVEI24CQ` while it read every shader for reversed steps.

## Next
Landed on main as f8066701; close.

## Evidence
- Criterion 1: all 39 `pow` were judged. Four squared a signed distance and are products now; the glance on blood is clamped; the shade by the place in a block is clamped, since a thin edge with four samples a pixel reads it outside the block.
- Criterion 2: the blood's half vector and the middle of a hat are mended. Left as they are: the axes of a block, which no shipped body makes nothing; the sky's bearing straight up, which only the hills at the horizon use; a drop that flies at no speed, which the content could ask for and does not (0.8 m/s at least).
- Criterion 3: 116 stills are at most 2 of 255 from main's before the clamp on the block. With it up to some 200 pixels a still differ, at thin edges, nearly all brighter; one was black and now has the cloth's colour (shelf, shaders/thin-edges-before-after.png, before on the left).
- Check, smoke (12 of 12) and Windows run 53200852420 passed on 008bc574, which is what landed.
- Reviews on the shelf, shaders/reviews/no-power-of-a-negative-r1.md and -r2.md.

## Harvest
- [x] learning: a picture from one card does not prove a shader right -> L-KZ6KCEUSFJWWELIY
- [x] learning: what is worked out from a place has to hold outside the block too -> L-LPL2G3HLCV345377, extended
