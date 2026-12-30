---
date: 2026-12-29
read_if:
  - you record per-tick combat telemetry or priority latches in core/battle/sim.pmr#land
refs:
  - core/battle/sim.pmr#land
  - core/battle/sim.pmr#resolve
---

# L-SVGA6QUO4YEGAPAJ Pass resolved tick into sim::land so AI resolve and player judge align on the same host tick

## Observation
sim::resolve calls sim::land while w.tick still holds the previous tick (tick - 1) and increments w.tick at the end of resolve, whereas fight::judge_blows and fight::judge_strikes call sim::land later in the same host tick after w.tick has incremented. Passing tick = w.tick + 1 from sim::resolve aligns AI-vs-AI and player-judged blows on the same host tick for per-tick priority latches such as w.react_tick.

## Why it matters
Comparing w.react_tick directly against w.tick inside sim::land makes AI blows appear one tick older than player-judged blows on the same host tick, breaking same-tick Hit-over-Blocked priority.
