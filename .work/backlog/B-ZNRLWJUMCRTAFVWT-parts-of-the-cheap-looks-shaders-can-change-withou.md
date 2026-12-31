---
created: 2026-12-31
---

# B-ZNRLWJUMCRTAFVWT Parts of the cheap looks' shaders can change without a test noticing

## Why
The reviews of the cheap looks (U-6IGK7TKXZMWI73SH) found parts of client/shaders.pmr that can be changed without a test noticing: the thresholds in `seen`, the contrast curve, a style's `body_fill` and the early return of the sky below the horizon. Two costs were left too: the clouds are worked out behind the ridges that hide them, and the ground hashes each corner of a square although neighbours share them. The campaign then measured a third: the blocks cost its frame 10 to 17 % more on an Intel HD 630 than before the looks, and resolve and post 11 to 14 % more.

## Done-when
- Each of the four parts has a test that fails when it is changed, or a line saying why none is worth it
- The two costs are measured on rob1's Intel chip, and removed where that gives more than the noise
- What the blocks and the post pass gained in cost is split between leaves, `body_fill`, haze, grain and the new `hash21`, each switched off in turn, and cut where the look does not need it

## Notes
- 2026-12-31, the campaign before (01598828) and after (446379a0) the looks on deb19's HD 630, 1920x1080, two passes that agree within 0.1 ms, median ms: blocks near 19.9 to 23.3, overview 7.2 to 8.0, flight 6.9 to 7.7, low 4.8 to 5.4 (p99 60.1 to 69.8, a house filling the view); resolve and post +0.5; sky 2.6 to 2.0. The campaign draws its own ground, so this says nothing of the battle's. `hash21` is the first suspect and only that. The processor pays too: handing the same near view to the driver went from 0.40 to 0.87 ms, though only shader text and four uniforms differ; look for the same in render_gate_crush on an Intel chip. Log on the shelf: campaign-spike/evidence/perf-cheap-looks-deb19.log
