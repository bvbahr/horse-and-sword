---
date: 2026-12-31
read_if:
  - you give an agent something new that content decides and a save holds
  - a sound save is refused as corrupt, or a restored room panics in its first snapshot
refs:
  - core/save/battle.pmr#WorldRestore.read
  - core/save/battle.pmr#max_formation_speed
---

# L-VYBA22MMRDFZTBL6 A save under edited content holds what only the old content allowed, and is fitted where it is read

## Observation
A save read under edited content can hold what only the old content allowed: more health than the body has now, a standard with a fighter who may bear none, a troop faster than its sets are, since a lone fighter in a kit of their own is faster than their troop. The first panicked far from the save, in the first snapshot, and the other two made a sound save look corrupt.

## Why it matters
Whatever a new kind of content lets an agent have needs three answers where the save is read: what a sound save may hold, which the bounds have to count, what an edit makes of it, and what stays refused as corrupt when nothing was edited.
