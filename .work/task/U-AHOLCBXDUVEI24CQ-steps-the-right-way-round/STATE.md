---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - No `smoothstep` of the client's shaders has a first edge that is not the smaller one, whether its edges are plain numbers or reckoned
  - Stills of the battle by day and night, near and far, are the same as main's but for rounding
  - A test refuses the reversed form where both edges are plain numbers, and fails on main's shaders
---

# task/steps-the-right-way-round

## Purpose
GLSL 3.30 leaves the result of `smoothstep` undefined when its first edge is not the smaller one. Some fifty calls in the client's shaders are written so, to get a falling curve. The cards tried so far draw it, but a friend's driver may not, and would then paint wrong surfaces on men, houses and trees without anything failing.

## Scope
In: every `smoothstep` in `client/shaders.pmr` and `client/ui/draw.pmr`, also those whose edges are reckoned or may be equal; a test that keeps the form out.
Out: how anything looks; other calls that GLSL leaves undefined, which are reported and not mended here.

## Context & constraints
- Counted on main 2027-01-01: 45 of 266 calls with plain numbers are reversed, and at least seven with reckoned edges, such as `smoothstep(pitch * 0.95, pitch * 0.18, px)`.
- The campaign's branch has its own additions to the same file and takes main in, so lines move as little as they can.
- Shader hot paths have their own pitfalls (L-65HNXYHG5XWE4SGE).

### Origin
B-YTDU3P4Y7KJDMZFR, found 2026-12-30 in the review of the five cheap looks, and older than they are.

## Next
Landed on main as f8066701, together with U-PVEAMHVWAFNNZEDK; close.

## Evidence
- Criterion 1: 52 calls turned, those with reckoned edges among them; every changed line was read by the lead and by the reviewer.
- Criterion 2: 116 stills by day and night, near and far, are at most 2 of 255 from main's. Of 14 turned calls that were broken on purpose, 12 show in those stills and 2 do not; the other 38 were not tried so.
- Criterion 3: the test in `client/shaders_test.pmr` refuses plain numbers the wrong way round and fails on the shaders as they were.
- Check, smoke (12 of 12) and Windows run 53198468861 passed on 2dae35cf, and again on what landed (Windows run 53200852420).
- Review on the shelf, shaders/reviews/steps-the-right-way-round-r1.md.

## Harvest
- [x] learning: a picture from one card does not prove a shader right -> L-KZ6KCEUSFJWWELIY
