---
status: accepted
importance: structural
date: 2026-12-22
read_if:
  - you vary how soldiers of a troop look or what they wear
  - you add items, gear, armour or troop tiers
refs:
  - content/render/units.json
  - client/faces.pmr
---

# D-6JB2OE7R4UTDWKBB Soldiers of a troop differ by the gear they carry, never by looks alone

## Context
A light mix of looks for the levies was designed on paper, in clothes only. The owner answered on drive-calls/2026-12-22c-soldier-variety (2026-12-22): three sorts of levy, standing anywhere by chance, but not yet and not so. "we will need actual gear/items in order to make this work. That is, like in Bannerlord, each troop has up to 4 variations, that are actual gear variations - not just visuals and gear quality will play a role too". The design should likely cover troop tiers too.

## Decision
What a soldier wears and carries is gear: items with a quality that combat reads. A troop has up to four sets of gear, and its soldiers differ because their sets differ. No variety in looks alone is built before items are designed and combat takes them into account.

## Why
- A difference the player sees then means something in the fight.
- Kinds of clothes drawn by the client alone would have to be thrown away once the host must know what each soldier carries.

## Consequences
- Until then every ordinary soldier of a troop type wears the same kit.
- The three sorts of levy (felt cap, long cloak, hood) become sets of gear and not looks.
