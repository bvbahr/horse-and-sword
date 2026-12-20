---
status: proposed
date: 2026-12-20
read_if:
  - changing melee directions or the telegraph
refs:
  - client/telegraph.pmr
  - content/battle/melee.json
---

# D-WOWQJTKSWEBSLYAT A melee direction names the side of the target a blow comes at

## Context
Each blow comes from one of a few directions, drawn as a bar over the attacker, and a defender blocks by guarding the matching side.

## Decision
A direction names the side of its target a blow comes at, so a defender guards the side of the screen the bar shows on.

## Why
Blocking is the read under time pressure, so it must not be a reversal. The owner's melee feel sheet asks whether to mirror it so the striker's own blow reads the same way too, a change of content only.

## Consequences
As built, a player's own left blow shows on their right.
