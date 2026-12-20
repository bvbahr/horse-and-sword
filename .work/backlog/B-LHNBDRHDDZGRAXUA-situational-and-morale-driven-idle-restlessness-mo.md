---
created: 2026-12-20
---

# B-LHNBDRHDDZGRAXUA Situational and morale-driven idle restlessness modulation

## Why
Owner feedback on Round 1 idle-motion review (restraint-level comment) approved 1.0x as the calm baseline and noted that unit veterancy and live tactical events (such as standing opposite a numerically superior enemy and feeling stressed) should dynamically raise or lower idle scale and fidget cadence.

## Done-when
- Idle posing accepts a per-unit or per-agent tension/veterancy multiplier driven by battle/unit state without adding silent fallbacks or exceeding the 5,000-agent render budget.
- Content parameters in content/render/idle.json define how tension and veterancy scale slot probability, breath rate, and restlessness bounds.
- A locked-camera comparison clip demonstrates calm veterans vs stressed/outnumbered troops cleanly.

## Notes
Origin: idle-motion/idle-motion.ask.json (restraint-level comment, U-J3RZPXZU2H7HKHGB).
