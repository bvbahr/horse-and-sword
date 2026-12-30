---
date: 2026-12-30
read_if:
  - adding or modifying edge-triggered snapshot latches or reordered-snapshot handling in client/served.pmr
refs:
  - client/served.pmr#view_with_prev
---

# L-JZTBGW2GDRGKU3GN Gate snapshot edge detectors on a monotonic high-water tick rather than frame told_at

## Observation
A snapshot bracket can move from an after-only tick (when playback lags the earliest held snapshot) back to an earlier before-tick once an older reordered datagram arrives. Overwriting an edge-triggered latch on non-advancing ticks replaces the latched byte with an older state, causing the subsequent return to the newer tick to emit a ghost edge.

## Why it matters
Any edge detector reading authoritative per-agent snapshot fields must compare against and advance its own strictly monotonic high-water tick rather than trusting per-frame `told_at` to be non-decreasing. Ignoring non-advancing ticks preserves the newest observed byte across reordered arrivals, handover fences, and death; this stops mattering only if the client snapshot buffer discards older arrivals before `bracket()` can expose them.
