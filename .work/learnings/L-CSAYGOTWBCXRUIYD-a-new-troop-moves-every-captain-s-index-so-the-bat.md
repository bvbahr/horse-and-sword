---
date: 2026-12-24
read_if:
  - you add, remove or reorder a troop in units.json
  - net:hash differs from main's after a change of content
refs:
  - content/battle/units.json
  - core/battle/world.pmr#digest
---

# L-CSAYGOTWBCXRUIYD A new troop moves every captain's index, so the battle's hash changes though the battle does not

## Observation
The unit table holds every troop's sets before all the captains, and an agent's hash covers the index of its entry. The swordsman without a shield changed net:hash at each tick it prints, with equal numbers alive. With the entries behind him mapped down by one inside the digest, 0 of 7206 lines of a run differed, at one and at four threads; the hash of the formations never did (2026-12-23).

## Why it matters
"The same hash as main" cannot be asked of a change that adds a troop. Ask for the mapped comparison instead, tick by tick, or a real change of the battle hides behind the expected one.
