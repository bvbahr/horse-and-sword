---
status: accepted
importance: structural
date: 2026-12-22
read_if:
  - you add items, sets of gear or a troop whose men differ
  - you write code that asks a formation or a troop what its men carry
refs:
  - core/battle/world.pmr#weapon_of
  - core/battle/content.pmr#read_units
---

# D-O5POPJ36FLPMY5D7 A troop names sets of items, and a fight sees only the entry each set becomes

## Context
Soldiers of a troop are to differ by real gear, up to four variations, and quality counts (D-6JB2OE7R4UTDWKBB). The owner, 2026-12-22: "everything may differ, but normally the troop has mostly homogenous equipment, but we shouldn't strictly assume it".

## Decision
A troop names up to four sets of items and one for a captain. At load each set becomes one entry of the unit table that the sim reads by a soldier's kind; the sim never looks at items. A soldier's set is drawn from who they are, by one function that host and client share. Code asks the soldier, never the formation or the troop, what a man carries. Riders and footmen do not mix in one troop for now, which the loader enforces.

## Why
The kind is one byte a soldier already has, so gear costs the tick, the wire and the save nothing. Items stay content, and a mod adds one without code. Riders among footmen would overlap in the files, and a sword is too short from a horse for the rule that reach spans both bodies.

## Consequences
A formation's pace and contact come from its men. Gear that wears down in a fight, or a free choice for every soldier, would not fit this and needs state of its own.
