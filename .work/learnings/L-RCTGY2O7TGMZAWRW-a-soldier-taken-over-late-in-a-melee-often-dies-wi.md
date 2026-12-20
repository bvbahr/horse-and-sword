---
date: 2026-12-20
read_if:
  - you script a take-over or a give-up in a render scenario
refs:
  - content/render/scenarios/render_gate_spectate.json
---

# L-RCTGY2O7TGMZAWRW A soldier taken over late in a melee often dies within seconds

## Observation
In s-spectate's scripted runs, the soldier taken over late in the melee often fell within a few seconds, before the scripted give-up came, so the run never exercised giving a soldier back.

## Why it matters
A scripted give-up must come soon after the take-over, or the run tests a fall instead of a release.
