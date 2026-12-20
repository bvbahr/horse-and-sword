---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - changing how blocks, reads or guards work
  - tuning the melee block or kill pace
refs:
  - core/battle/melee.pmr#defend
  - core/battle/sim.pmr#defend
---

# D-PHKQF4NDUH5N6FDD Every fighter holds a guard, and a blow is judged against it

## Context
Avatars and agents are struck by the same blows, and the client must show what a defender is guarding.

## Decision
Every fighter holds a guard until it turns it; an agent turns it by a read drawn when a blow lands on it, and keeps it after. A blow is judged against the guard held, read or not, so the read chance is no longer the block chance.

## Why
One way for avatar and agent blows, a guard the client can show, and a block that does not depend on who struck.

## Consequences
Fewer fall than before (crush, 600 ticks: 3,534 of 5,000 alive against 3,079); the pace is on the owner's melee feel sheet.
