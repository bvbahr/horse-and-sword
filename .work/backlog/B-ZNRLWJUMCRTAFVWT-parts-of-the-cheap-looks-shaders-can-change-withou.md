---
created: 2026-12-31
---

# B-ZNRLWJUMCRTAFVWT Parts of the cheap looks' shaders can change without a test noticing

## Why
The reviews of the cheap looks (U-6IGK7TKXZMWI73SH) found parts of client/shaders.pmr that can be changed without a test noticing: the thresholds in `seen`, the contrast curve, a style's `body_fill` and the early return of the sky below the horizon. Two costs were left too: the clouds are worked out behind the ridges that hide them, and the ground hashes each corner of a square although neighbours share them.

## Done-when
- Each of the four parts has a test that fails when it is changed, or a line saying why none is worth it
- The two costs are measured on rob1's Intel chip, and removed where that gives more than the noise

## Notes
TODO
