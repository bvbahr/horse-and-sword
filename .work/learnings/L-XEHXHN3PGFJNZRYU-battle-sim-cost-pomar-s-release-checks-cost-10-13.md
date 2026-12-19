---
date: 2026-12-19
read_if:
  - you tune the battle sim or judge pomar's performance dimension
refs:
  - core/battle/sim.pmr
  - content/battle/tuning.json
---

# L-XEHXHN3PGFJNZRYU Battle sim cost: pomar's release checks cost 10-13 percent; our grid and retarget tuning cost more

## Observation
Language: `--release` keeps bounds, overflow, divide and conversion checks; against `--unchecked` they cost 10 to 13 percent of a crush tick on deb19, and the generated C is plain scalar (vectorisation not inspected). Our design: the content values `cell_size` and `retarget_ticks` move the tick more than the language does (4 m cells take the crush from 3.7 to 6.4 ms p99 at one thread; retargeting every tick, 4.4 ms). Validation guards only their lower bound; the crush bench guards the rest.

## Why it matters
Headroom is lost to tuning sooner than to the language, so the crush bench must run after any change to those values or to steer.
