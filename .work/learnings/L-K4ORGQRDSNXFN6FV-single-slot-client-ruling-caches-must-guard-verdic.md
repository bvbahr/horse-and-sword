---
date: 2026-12-28
read_if:
  - changing client/stops.pmr#rule, core/net/fighter.pmr#embody, or client/served.pmr#heed verdict handling
refs:
  - client/stops.pmr#rule
  - core/net/fighter.pmr#embody
  - client/served.pmr#heed
---

# L-K4ORGQRDSNXFN6FV Single-slot client ruling caches must guard verdict tick order and retain awaiting blows across embody

## Observation
Host verdicts can arrive out of order (for example when a later blow fails readiness immediately while an earlier blow stays pending, or when datagrams reorder) and can also arrive after the player has embodied a new soldier. Clearing pending awaited blows on embodiment drops delayed prior-body verdicts from telemetry, stops, and the blow log, while overwriting a single-slot agent ruling without checking tick order lets an older verdict clobber a newer blow's stop ruling.

## Why it matters
Any client cache that stores one ruling per agent must ignore older landing ticks, and fighter embodiment must retain pending blows with their originating attacker so telemetry and stop rulings record against the right body while HUD display stays gated to the current body's newest released blow. This stops holding only if the protocol guarantees strict in-order delivery and discards prior-body verdicts on the host.
