---
created: 2026-12-20
---

# B-2LJRAY4TEP5LX45A render-tiered is voided as noisy in every gate run on gpc21

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Every render gate on gpc21 on 2026-12-20 voided render-tiered (frame p50 about 0.6 ms) as noisy: its p50 varied 0.23 over its mean between repeats, against cv_max 0.10, also in a run started at load 1.07 with the GPU idle (s-banners-avatars, gate3). At 0.6 ms a frame, scheduler and driver jitter are a large share of it, so the bench never yields a verdict. Options: more frames or repeats per run, a cv_max of its own, or drop it from the gate if render-gate and crush already cover the tiered path. Its p50 and p99 are far inside the bars in every run (16.7 / 33.3 ms).
