---
status: accepted
date: 2026-12-30
read_if:
  - you change when a client learns that a blow is stopped
  - you change how the touches of one tick land, or how long a released blow takes
refs:
  - core/battle/sim.pmr#least_release
  - core/battle/sim.pmr#land_touch
---

# D-JKE3RIV6OCL5YGON The stop of a soldier's blow by contact is told as it happens, never foreseen

## Context
A soldier's blow that lands by contact meets the first thing its weapon touches, tick by tick over the strike (D-ENMXGY6ZVKDLQPSP). The table it replaces knew at the start of a blow whether a guard would stop it, and told clients so at once.

## Decision
Nothing foresees the stop of a soldier's blow by contact: it is told on the tick of the touch. A cocked blow that is let go is never shorter than its strike. All touches of one tick land, in the order of their strikers, also that of a striker felled earlier in the same tick.

## Why
Foreseeing means sweeping the rest of the strike anew each tick, against people who still move, which costs several times what the sweep itself does and can be wrong. A release shorter than the strike would have the weapon leap over the first part of its way and whoever stands in it. If only the first touch of a tick landed, who strikes first would depend on the numbering of the soldiers.

## Consequences
A client sees a soldier's blow stop as it stops, with no time to prepare the picture. A player's own blow is still foreseen by the guard it aims at.
