---
date: 2026-12-19
read_if:
  - you write or judge a bench scenario or a gate measurement
refs:
  - content/battle/scenarios/crush.json
---

# L-UYSWFZZEQBIVWCNK A gate scenario must keep most agents in contact for the whole timed window

## Observation
Our design: the first battle scenario marched for 20 s and only its front ranks fought, so its p99 overstated the margin about threefold; the crush keeps nearly all agents fighting and its 600-tick window covers the dense fight, whose cost peaks early.

## Why it matters
Every spike gate, and the bench runner, should be judged on the worst sustained case, not an average one.
