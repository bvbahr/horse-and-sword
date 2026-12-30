---
date: 2026-12-29
read_if:
  - you change snapshot far_every, silence probing, or send-buffer budgets in core/net/snapshot.pmr
refs:
  - core/net/snapshot.pmr#silence_probe_ticks
  - content/net/net.json
---

# L-RQXNX3OG5YVH4CPD Decouple snapshot out-of-reach silence probe floor from far_every

## Observation
Deriving the silence probe interval directly from the far-tier update cadence halves the probe interval when far_every drops from 4 to 2, doubling dead-peer probes past the send-buffer budget. Enforcing an explicit 200 ms floor decoupled from far_every keeps silent-peer probe traffic bounded regardless of far-tier cadence.

## Why it matters
Tightening far-tier snapshot cadence to smooth distant formations must not silently regress dead-peer bandwidth or send-buffer invariants.
