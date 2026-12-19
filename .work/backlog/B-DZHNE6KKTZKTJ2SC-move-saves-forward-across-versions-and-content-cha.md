---
created: 2026-12-19
---

# B-DZHNE6KKTZKTJ2SC Move saves forward across versions and content changes

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
The save is format version 2 and is read by exact match (core/save/battle.pmr#restore). From the version before the first save is shared, moving a save forward needs a step per pair of versions. The save already names each formation's side and unit id, so adding or removing units no longer shifts it. What it cannot survive is a mod that renames or removes a unit it names. Content moves forward the same way, so the two migrations are one design.
