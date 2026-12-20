---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you add a blow kind, change melee timing, or pose bodies for fighting
refs:
  - content/render/poses.json
  - client/poses.pmr#turn_of
---

# D-7CAS6HOYCL2TESCZ Blow poses are keyed by melee direction and strike on the landing tick

## Context
s-blow-poses draws wind-ups, strikes and guards on the bodies, from the melee state snapshots already carry. The owner asked for chop and thrust and a 300 ms wind-up next (s-chop-thrust).

## Decision
Poses are content per rig and per melee direction, matched by the direction's name. The strike fills the last share of the wind-up and ends on the blow's landing tick, then the limb recovers. A body belongs to at most one rig; a detail tier whose form names no limbs is posed still.

## Why
Keying by name makes a new blow kind a content addition. Ending the strike on the landing keeps the verdict with the blade (D-FGZVB444O5T66XOK); striking after the landing showed the result about 90 ms before contact. Far tiers have no limbs to move, so posing them would be pure cost.

## Consequences
A change to the directions in melee.json must be mirrored in poses.json, and a client test fails until it is. A shorter wind-up shortens the strike with it.
