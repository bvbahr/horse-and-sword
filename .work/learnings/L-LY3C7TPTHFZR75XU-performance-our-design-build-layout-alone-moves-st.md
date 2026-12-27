---
date: 2026-12-27
read_if:
  - you judge a speed change by one phase or by a single run of the tick
refs:
  - mise-tasks/bench/gate
---

# L-LY3C7TPTHFZR75XU Performance (our design): build layout alone moves steer by up to 0.35 ms

## Observation
Between builds of the same steer code on deb19, build layout alone moved the steer phase by 0.2 to 0.35 ms on the crush.

## Why it matters
A change to another phase looks better or worse by that much for no reason of its own. Judge it by its own phase, and the whole tick only by bench:gate.
