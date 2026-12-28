---
date: 2026-12-27
read_if:
  - you implement or profile swept contact tests for melee strikes
refs:
  - core/battle/sim.pmr#resolve
---

# L-ZPB5TZC75DOF45ZE Following a strike tick by tick costs half of checking it whole at landing

## Observation
In the 5,000-man crush benchmark on deb19, checking a melee strike tick by tick during its active window cost 8.93 ms p99 (later reduced to 6.78 ms with exact bounds), whereas evaluating the entire strike sweep at the single landing tick cost 17.94 ms p99 on one thread.

## Why it matters
Evaluating the sweep incrementally each tick amortises work across ticks, avoids re-testing long multi-tick paths against all nearby fighters on landing, and stops early as soon as a blow makes contact.
