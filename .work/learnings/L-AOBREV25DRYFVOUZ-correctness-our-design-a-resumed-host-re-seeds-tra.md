---
date: 2026-12-20
read_if:
  - you change what a host saves or how it resumes
refs:
  - core/net/serve.pmr
---

# L-AOBREV25DRYFVOUZ Correctness (our design): a resumed host re-seeds transport state and starts its clock at the saved tick

## Observation
The snapshot host's rest positions for dead agents are transport state a save leaves out, so a resumed room re-seeds them from the world. And the host's tick clock must start at the saved tick: started at zero, a resumed host never ticked.

## Why it matters
Both pass a per-tick digest check run on the room alone; only a run through the server finds the clock.
