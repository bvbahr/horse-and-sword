---
date: 2026-12-22
read_if:
  - you measure what a drawing or posing change costs
  - a render bench must resolve less than half a millisecond
refs:
  - content/bench/benches.json
---

# L-PUYFYANPURGO4E47 On a loaded host one client binary's bench differs from itself by up to 15 percent, so interleave runs, or show the pass every other frame

## Observation
Posing p50 of one binary differed from its own by up to 15% on gpc21 under load 20 to 38, and whole runs could not resolve a GPU cost under about 0.3 ms even with the switch on and off in turn, since the GPU's clock wanders between runs.

## Why it matters
Interleaved runs compared by rank still told two builds apart for posing. For a pass, a scaffolded build that showed it in every other frame of one run resolved 0.05 ms, as both halves then share the clock.

Two ways of drawing shown in turn have to share their buffers. Two renderers that were the same but had buffers of their own differed by 0.3 ms.

Two builds that cannot share a run can still be compared, since the battle of a bench goes by its frames (D-BVLTGV3LTDOXIAG7): frame k shows the same moment in every run, and other work on the host only ever makes it slower. The least time of each frame over five runs, then the median over the frames, put the 3080 Ti at 55 % of an older build, and at 54 to 55 % with any one pair of runs left out. The medians of the same single pairs lay between 52 and 66 %, as the load went from 28 to 72. On quiet rob1 both ways gave the same.
