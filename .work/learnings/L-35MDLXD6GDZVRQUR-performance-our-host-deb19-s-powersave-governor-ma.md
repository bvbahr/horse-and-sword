---
date: 2026-12-20
read_if:
  - you time ticks paced to real time, or judge a bench on deb19
refs:
  - content/bench/benches.json
---

# L-35MDLXD6GDZVRQUR Performance (our host): deb19's powersave governor makes a paced tick cost about 4.5 times a back-to-back one

## Observation
Under deb19's powersave governor (intel_pstate, energy preference balance_performance) a 30 Hz tick runs at 800 MHz in the idle gaps: the co-op tick's p99 is 8.3 ms paced against 1.8 ms back to back. With another core busy, which holds the shared clock up, paced p99 is 1.85 ms; cold caches cost at most 3 %.

## Why it matters
A paced bench on a clocking-down host measures its power policy, not the code; the gate's definition on such a host is the owner's call (drive-calls/2026-12-20f-gate-clock).
