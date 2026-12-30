---
needs: owner
created: 2026-12-19
---

# B-VZDKRZFTAPB4UMOX Set the LOD distances with the look and equipped gear

## Why
The M0 margins (full detail everywhere costs at most about 0.6 ms over tiered on gpc21) invite raising the tier distances in content/render/render.json, but the real look and equipped gear add blocks per agent and change both what a tier shows and what it costs. The owner agreed (2026-12-19) to set the distances then: measure on gpc21 and turd1, and choose by eye from a before/after sheet along the crush path. After the M0 exit call.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
- client/tier_hold_test.pmr says the shipped hold and edges (5, 75, 200 m) in its text: a change of distances changes that test with it. No test fails when a man who falls is held to the far form of his standing body.
- The margins of M0 are gone: on 2026-12-30 every agent at full detail took 17.6 ms at p99 on rob1's processor (render-gate-full, main at c0e5803a), over the 16.67 ms of 60 fps. Raising the distances costs frame time that has to be measured first.
