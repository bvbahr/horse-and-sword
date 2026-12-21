---
date: 2026-12-21
read_if:
  - you measure start-up or first frames on Mesa
refs:
  - toolchain/env.sh
---

# L-J374MLNHTCCHCUGW Mesa's shader cache is per checkout under our tasks, so test a cold start on purpose

## Observation
The tasks set XDG_CACHE_HOME to the checkout's own build folder, and Mesa keeps its shader cache there too. So the cache is cold in a new checkout, a new worktree or after a clean, and warm otherwise, whatever the user's own cache holds.

## Why it matters
A smooth start says nothing about a cold one. MESA_SHADER_CACHE_DISABLE=true before the task gives a cold start without deleting anything.
