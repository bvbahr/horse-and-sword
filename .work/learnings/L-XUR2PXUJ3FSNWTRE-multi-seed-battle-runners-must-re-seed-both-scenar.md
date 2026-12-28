---
date: 2026-12-26
read_if:
  - you write a multi-seed battle runner, trial harness, or observer next-seed replay
refs:
  - core/battle/content.pmr#Content.load
  - client/observer.pmr#Sim.make
  - bench/battle/main.pmr#run_trials
---

# L-XUR2PXUJ3FSNWTRE Multi-seed battle runners must re-seed both scenario.seed and battle.melee

## Observation
Content.load bakes scenario.seed into battle.melee once via unseeded.seeded(scenario.seed). Mutating only copy.scenario.seed when running another trial or pressing next-seed leaves battle.melee.seed fixed at the initial scenario seed, causing melee RNG rolls to repeat across seeds.

## Why it matters
Any harness that reuses loaded Content across multiple seeds must call melee::seeded(copy.melee, seed) alongside updating copy.scenario.seed, or multi-seed variance and replay divergence tests silently measure the same melee rolls.
