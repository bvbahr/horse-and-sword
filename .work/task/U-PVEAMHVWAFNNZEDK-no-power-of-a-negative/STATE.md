---
phase: execute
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
The same coder writes the squares as products and judges the edge cases.

## Evidence

## Harvest
