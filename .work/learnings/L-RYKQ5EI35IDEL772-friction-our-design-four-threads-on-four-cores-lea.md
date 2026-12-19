---
date: 2026-12-19
read_if:
  - you judge a multi-threaded bench on deb19 or choose a noise metric
refs:
  - content/bench/benches.json
  - bench/runner/stats.pmr
---

# L-RYKQ5EI35IDEL772 Friction (our design): four threads on four cores leave the sim gate's noise to the host

## Observation
Our design: a five-repeat four-thread crush on deb19, which has four cores, shows about one repeat in three with a p50 25 percent over the rest, where the one-thread run spreads 0.3 percent. Four threads leave no core for ssh and the system. The p99 of 600 ticks is bimodal on its own, so the noise metric is p50.

## Why it matters
The four-thread sim gate's noise is the host's load by design, so its limit is looser and a tighter one would void good runs.
