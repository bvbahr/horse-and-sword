---
status: accepted
date: 2026-12-20
read_if:
  - you change what happens when a player's avatar dies
  - you design the order of command between players
refs:
  - content/battle/units.json
---

# D-RB4TO5AOHJ4AFRBW A fallen avatar keeps ordering, then takes over a soldier of their own on foot

## Context
Sheet drive-calls/2026-12-20c, answer `fallen-avatar`: order-then-take-over, a soldier on foot. The owner's comment: "maybe we haven't captains yet, but there'd be a succession order (at some point) so there'd be commander/marshal (top dog) then (maybe) there are generals and then captains etc".

## Decision
A fallen avatar keeps giving orders, and after a delay set in content takes over a living soldier of their own, on foot. The succession order between players is later work (B-E43CZ2ZHDL4HD5PK), not part of this decision.

## Why
- A fall then never ends anyone's feel test, and the player is never left idle.
- Avatars on horseback are out of M1, so the soldier is on foot.
- The owner expects a succession of command later, which the deferred hierarchy of D-4V36OLH2HLC3LFL4 will hold.

## Consequences
- The delay is content, so its feel is tuned in play.
- Slice 6 builds the take-over with the seats' formations.
