---
date: 2026-12-19
read_if:
  - you tune the battle sim or judge pomar's performance dimension
refs:
  - core/battle/sim.pmr
  - content/battle/tuning.json
---

# L-XEHXHN3PGFJNZRYU Battle sim cost: the checks --unchecked removes cost a few percent of a tick; our grid and retarget tuning cost more

## Observation
Language: `--release` keeps bounds, overflow, divide and conversion checks, and `--unchecked` turns off only the overflow and conversion ones; bounds and divide checks stay in every build (pomarlang README, tried with 0.1.2). Against `--unchecked`, those two cost about 1 percent of a crush tick and 7 percent of a bench tick at one thread on deb19 (e75384a, three runs each, load 0.3 to 0.6). U-22TSEVBGCRRGGJ2E measured 10 and 12 percent on the sim of its day and took the difference for all four checks. The generated C is plain scalar (vectorisation not inspected). Our design: the content values `cell_size` and `retarget_ticks` move the tick more than the language does (at e75384a, 4 m cells take the crush from 4.1 to 7.3 ms p99 at one thread; retargeting every tick, 4.8 ms). Validation refuses values that would be wrong (cells under two radii) and keeps both in wide ranges, but not their cost; the crush bench guards that.

## Why it matters
Headroom is lost to tuning sooner than to the language, so the crush bench must run after any change to those values or to steer. What `--unchecked` removes is what a Rust release build drops, so it is also about what Rust would save; the cost of bounds checks, which both keep, was not measured.
