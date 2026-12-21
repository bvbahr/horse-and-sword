---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you add a blow kind or a weapon, change melee timing, or pose bodies for fighting
refs:
  - content/render/poses.json
  - client/poses.pmr
supersedes:
  - D-7CAS6HOYCL2TESCZ
---

# D-LNZ4VMVM7D3GNOV5 Blow poses are keyed by blow kind and guards by aim, and strike on the landing tick

## Context
s-chop-thrust gave weapons blow kinds per aim (sword chop high and thrust low, spear overarm and underarm, axe chop) and asked that blows and guards read from the bodies, not bars and plates. The owner judged the look on drive-calls/2026-12-21a-chop-thrust.

## Decision
A rig's blows are content keyed by the melee's blow kinds, and its guards by its aims, so a body strikes what its unit's weapon offers at an aim. The client maps a blow's aim to its kind through the roster unit's weapon, so the wire and the sim carry only the aim. The raise fills the first 60% of the wind-up and the strike the last 40%, ending on the blow's landing tick; 300 ms of recovery follow. Far tiers with no limbs are posed still.

## Why
Keying by name makes a new blow kind or weapon a content addition. Ending the strike on the landing keeps the verdict with the blade (D-FGZVB444O5T66XOK). Mapping on the client keeps the sim and wire unchanged by how a blow looks.

## Consequences
A blow kind in melee.json without a pose in poses.json fails a client test.
