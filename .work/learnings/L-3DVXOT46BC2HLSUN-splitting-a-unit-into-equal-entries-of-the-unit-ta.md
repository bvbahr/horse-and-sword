---
date: 2026-12-22
read_if:
  - you bring sets of gear or new units in without changing play
refs:
  - core/battle/world.pmr#digest
---

# L-3DVXOT46BC2HLSUN Splitting a unit into equal entries of the unit table keeps the battle's digest

## Observation
With each unit split into four equal sets drawn per soldier, and the armour rule in at zero, the crush ended on the same digest. The digest leaves out a soldier's kind.

## Why it matters
Sets can come first and prove that nothing changed, before any value does. A wrongly restored set does not show in the digest at once.
