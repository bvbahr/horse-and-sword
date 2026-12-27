---
status: accepted
date: 2026-12-27
read_if:
  - you change how a player's own blow is told in first person
  - you change the crosshair or blow verdict markers
refs:
  - client/crosshair.pmr#draw
  - content/render/results.json
---

# D-CCUSDF3KVZWTDFSK In first person the own blow is told at the crosshair

## Context
In third person a bar over the player's head tells whether their blow hit, was stopped, or missed. In first person that bar is out of view, leaving the player blind to their own blows until bodies react and sound exists.

## Decision
In first person the player's own blow verdict is shown briefly at the crosshair (red wedges for a hit, a pale shield for a stopped blow, nothing for a miss) rather than as a mark on the man struck.

## Why
A mark on the man struck is hidden by his shield or the player's own arm at impact in two of three cases. The player's eye is already on the crosshair, where the two signs cover at most a tiny fraction of a nearby man and stay legible on mail, cloth, skin, and dark backgrounds. Approved by the owner on drive-calls/2026-12-26g-spear-and-blow (blow-sign: good).

## Consequences
Third person keeps its bar unchanged. Both signs remain candidates to retire once bodies react to blows and sound carries the feedback.
