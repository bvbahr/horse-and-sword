---
status: accepted
date: 2026-12-21
read_if:
  - you change melee feedback, the result flashes, hit reactions or combat sound
refs:
  - content/render/results.json
  - client/results.pmr
---

# D-F5DKX2I3LIIYXQX3 Blows and guards read from the bodies; the result flashes stay until hits react and sound

## Context
TODO: the forces and constraints that made a decision necessary.

## Decision
The telegraph's blow bars and guard plates are gone: a blow and a guard read from the fighters' bodies alone. The hit, blocked and missed flashes over the avatar and the mark of what hit it stay until bodies react to hits and combat has sound, and are dropped then (the owner, drive-calls/2026-12-21a-chop-thrust).

## Why
Bars and plates were placeholders the owner asked to replace with bodies. Without hit reactions or sound, dropping the flashes would leave a blow's result unread until a fall, 12 to 18 blows later.

## Consequences
TODO: what this makes easier, harder, or forbidden from now on.
