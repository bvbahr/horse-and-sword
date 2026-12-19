---
date: 2026-12-19
read_if:
  - deciding whether single player bypasses the network; costing the host
refs:
  - core/net/serve.pmr
---

# L-TLE3OITEX6BRTKCD The 20 Hz snapshot encoder is cheap enough for single player to use the full network path

## Observation
At 5,000 agents over loopback a snapshot costs 0.54 ms p99 to encode, about 2.6 KB; at 1,000 on the owner's laptop 0.25 ms.

## Why it matters
Single player runs the same host and wire as multiplayer, so there is one code path to test.
