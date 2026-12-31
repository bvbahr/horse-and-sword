---
status: accepted
date: 2026-12-31
read_if:
  - you let somebody wear items that no set of a troop has together
  - you put bodies together from parts
refs:
  - core/battle/content.pmr#body_of
  - core/battle/content.pmr#add_own
---

# D-JXCADRYNZO47MWHP A fighter's own kit is worn by the body of whoever has the same items, and there is no other

## Context
A fighter can have a kit of their own, whatever troop they stand in. A battle's bodies are drawn, posed and struck at as they were modelled for the sets and captains of the troops, and there are ten such kits today. The gear a campaign sells makes many more.

## Decision
A kit is had only if some body wears those items already: the first set, or else the first captain, with the same items lends its body, whatever the grades. Any other kit is refused by name.

## Why
What is drawn is what is struck at (D-ENMXGY6ZVKDLQPSP). A kit shown on the nearest body would strike and guard with what nobody sees. Grades change numbers and not shapes, so they do not count. Choosing by the items also needs no list of who may wear what, which would have to be kept beside the troops.

## Consequences
What can be sold and worn together is what the troops' sets show, until bodies are put together from parts; whether that is built is asked on the own-gear sheet. A new set in `units.json` makes a new kit possible with no other change.
