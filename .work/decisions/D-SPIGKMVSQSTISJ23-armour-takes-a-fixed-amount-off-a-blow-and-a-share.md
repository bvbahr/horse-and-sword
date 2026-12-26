---
status: accepted
date: 2026-12-22
read_if:
  - you change what a blow does to one who wears armour
  - you balance troops against each other
refs:
  - core/battle/sim.pmr#land
---

# D-SPIGKMVSQSTISJ23 Armour takes a fixed amount off a blow, and a share always passes

## Context
Armour must count in a fight. The owner chose the clear step on drive-calls/2026-12-22g-items (2026-12-22): mail makes 100 retainers worth about 180 levies. What it takes off a blow followed from that and moved as combat did: 2.5 then, 2.9 since 2026-12-23. On 2026-12-26 they dropped that worth as a bar, since nobody is owed a balance yet, so a change to combat no longer has to move the armour with it.

## Decision
A blow does its damage by the weapon's quality, less the sum of all armour worn, but never less than a share set in content. The same rule holds for players and soldiers.

## Why
A percentage off is the same as more health and gives no weapon a point. A fixed amount makes heavy blows beat mail without damage types. The share that passes keeps numbers winning against any armour.

## Consequences
Small grades of armour hardly matter, and quality lives in weapons. Armour past the point where a blow is down to its share does nothing more against that weapon: for a sound spear that is 4.69, so the best troop's armour stays below it, or the next better coat is worth nothing against levies. Armour by the part of the body that is struck waits for blows that know what they touch (B-OWVAOEYG3K3XGGDS).
