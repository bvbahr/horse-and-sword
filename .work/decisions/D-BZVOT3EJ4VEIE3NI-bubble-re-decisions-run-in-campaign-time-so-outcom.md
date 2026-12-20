---
status: accepted
date: 2026-12-19
read_if:
  - you are changing how parties near players react between daily ticks
  - you are writing a rule whose amount depends on elapsed time
refs:
  - core/campaign_content/build.pmr
  - core/campaign/motion.pmr
  - core/campaign/rules.pmr#fill_party_extra
---

# D-BZVOT3EJ4VEIE3NI Bubble re-decisions run in campaign time, so outcomes do not depend on frame rate

## Context
U-YXL6UXBTDOJOZX52: parties near a player re-decide between daily ticks (D-SI2UIL3H3IARI4KM). A per-frame or per-N-frames trigger would make outcomes vary with frame rate and host.

## Decision
The re-decide period is a number of seconds of play in the scenario (`bubble.period_seconds`), which loading converts to campaign days through `day_seconds`, and rules scale their amounts by `world.elapsed`, the campaign time since the party last decided.

## Why
Host and client sim must agree whatever the frame rate; time-scaled amounts make a longer gap give a proportionally larger effect rather than a different one.

## Consequences
First re-decides are staggered across the period so they do not land on one frame. Rule authors must use `world.elapsed` for any per-time amount.
