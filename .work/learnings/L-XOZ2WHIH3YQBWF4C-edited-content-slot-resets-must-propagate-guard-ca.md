---
date: 2026-12-28
read_if:
  - you change edited-content save restoration, WorldRestore cancellation flags, or fight::Judge guard history
refs:
  - core/save/battle.pmr#WorldRestore
  - core/net/fight.pmr#get
---

# L-XOZ2WHIH3YQBWF4C Edited-content slot resets must propagate guard cancellation into fight::Judge without erasing pre-restore history

## Observation
When restoring a save under edited content clears a live avatar's active guard (for example after slot or loadout normalization), world state clears the guard immediately, but the persisted Seat guard timeline in fight::Judge still ends with the pre-save raised mark. Clearing the guard only in World leaves a phantom active guard on subsequent strikes, while wiping the entire guard history breaks evaluation of older strikes that were legitimately covered before restoration.

## Why it matters
Threading per-agent guard cancellation through WorldRestore into fight::get and appending a lowering mark capped at the save tick preserves pre-cancellation history, upholds the guard-mark save invariant, and ensures post-restore strikes are judged unblocked.
