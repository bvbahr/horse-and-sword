---
status: accepted
date: 2026-12-30
read_if:
  - you are changing how a save, a live reload or a new weapon treats a blow being wound up
  - you are reading or writing World.spent
refs:
  - core/save/battle.pmr#refit_spent_blow
  - core/battle/world.pmr#can_hold_spent
---

# D-LNJPTNUS33QTGKEP A saved blow that has struck stays spent under edited content or is called off

## Context
A blow makes one contact (D-ENMXGY6ZVKDLQPSP), and a soldier's `spent` says that it has. Edited content can shorten the strike under a saved blow, take the strike away, or switch contact off, so that `spent` no longer fits the blow it was saved with.

## Decision
A restored blow that has struck lands within the edited strike and stays spent, or it is called off. `spent` is never cleared while the blow still winds up. Only soldiers carry `spent`: a save that has it on a player's avatar is damaged, because the host judges a player's blows itself and keeps their tick apart.

## Why
Clearing the mark alone looks harmless and is what a field out of range usually gets, but the new strike's sweep then begins on that blow and it strikes twice. With contact off, the blow lands by the lookup, which never asks `spent`, so calling it off is the only safe answer there.

## Consequences
Whatever else can change the timing or the weapon under a blow owes it the same: the live reload and the arming of a new bearer do not do so yet. If a player's blow should ever use `spent`, the refusal in the save has to go with it.
