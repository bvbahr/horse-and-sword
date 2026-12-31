---
status: accepted
date: 2026-12-31
read_if:
  - you change how a mounted soldier closes, stands or passes in a fight
  - you give a rider another weapon
refs:
  - core/battle/sim.pmr#ride_beside
  - core/battle/melee.pmr#flank_sin
  - core/battle/items.pmr#mounted_reach
  - core/battle/riding_in_test.pmr
---

# D-KMYB2S65CFDX3CLW A mounted sword is used beside the horse, at an angle and a reach the content sets

## Context
A rider with a sword used to fight as one with a lance: nose to the foe, striking from as far off as the blade would go. The owner (2026-12-30): "a mounted sword wielder needs to get closer to the target in order to hit the target".

## Decision
A weapon says how far to the side of the horse it is used, and an item how far it reaches from the saddle. A rider whose weapon is used to the side comes in close and keeps his foe beside the horse. A lance says nothing of the kind, and its rider fights as before.

## Why
The horse's neck and head are where a man on foot would have to stand to be struck over the nose, so a sword only looks right, and only gets near enough, from beside him. The reach is less than on foot because the arm goes down past the horse. Both are content because each weapon differs, and because they are what the owner tunes.

## Consequences
The time a rider has to strike in runs only while the foe is within that reach, so a pass does not use it up on the way in. A new weapon for riders needs an answer to both, or it is taken for one that strikes over the nose.
