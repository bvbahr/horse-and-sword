---
status: accepted
date: 2026-12-27
read_if:
  - you change how a player's own blow is told in first person
  - you change the crosshair or blow verdict markers
refs:
  - client/crosshair.pmr#draw
---

# D-CCUSDF3KVZWTDFSK In first person the own blow is told at the crosshair

## Context
In first person the own body is out of view and there is no combat sound, which left the player blind to what their own blows did.

## Decision
In first person the player's own blow verdict is shown briefly at the crosshair (red wedges for a hit, a pale shield for a stopped blow, nothing for a miss) rather than as a mark on the man struck.

## Why
A mark on the man struck is hidden by his shield or the player's own arm at impact in two of three cases. The player's eye is already on the crosshair, where the two signs cover at most a tiny fraction of a nearby man and stay legible on mail, cloth, skin, and dark backgrounds. Approved by the owner on drive-calls/2026-12-26g-spear-and-blow (blow-sign: good).

## Consequences
Third person has no such sign: there the bodies alone tell a blow (D-XA3RHNWSWGJBM7UD). Both signs remain candidates to retire once there is combat sound that carries the feedback.
