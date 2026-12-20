---
date: 2026-12-20
read_if:
  - tuning the melee wind-up or budgets
refs:
  - content/net/net.json
---

# L-5AMK6IT6CDE2SVCM With the result due at the landing, a short wind-up only shortens the defender's window

## Observation
Once the player's result was due at the blade's landing rather than within a budget of their input, the check that the wind-up outlast the melee budget lost its reason: the wind-up no longer hides latency for the striker.

## Why it matters
The wind-up is now only the defender's time to read, so it is a feel call, not a network constraint; blows at an avatar are held to `hold_ms` instead.
