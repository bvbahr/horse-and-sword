---
created: 2026-12-19
---

# B-IYFL4BPH76ABNDFJ Small render-gate leftovers

## Why
- HOST_SILENT_S belongs in content/net/net.json.
- core/net/probe.pmr Series grows by one value per frame through core/net/pilot, unbounded once the client uses pilot.
- The per-tier mean in client/bench.pmr divides by a time histogram's count rather than a kept count of its own.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
TODO
