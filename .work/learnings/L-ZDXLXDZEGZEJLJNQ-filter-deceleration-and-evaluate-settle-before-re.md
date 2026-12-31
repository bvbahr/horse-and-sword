---
date: 2026-12-29
read_if:
  - you change halt settle detection, idle deceleration filtering, or halt_at_s latching in client/idle.pmr
refs:
  - client/idle.pmr#step_track_with
---

# L-ZDXLXDZEGZEJLJNQ Filter deceleration and evaluate settle before re-latching halt_at_s in client/idle.pmr

## Observation
Quantized snapshot velocities produce single-frame speed cliffs and stepwise deceleration that chatter `halt_at_s` across three or more settle arms during a single formation halt. Checking `halt_at_s < 0.0` before computing the settled predicate also leaves a stale settle latch active across re-accelerations.

## Why it matters
Halt settle animations stay single-shot under both loopback and LAN jitter only when deceleration is filtered across frames and the settled state is evaluated before testing `halt_at_s`. This applies as long as client idle transitions are driven by quantized snapshot velocities.
