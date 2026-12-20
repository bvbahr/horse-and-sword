---
created: 2026-12-19
---

# B-27IGN5GZWZOI2E7T Battle save and resume hold formation orders and avatars

## Why
Orders and avatars now carry state across ticks that save format version 2 does not hold (L-WOHG5J7H6X2YY4HE), so a resumed battle would lose them.

## Done-when
- a save taken mid-order with avatars resumes to the same state hash as the uninterrupted run

## Notes
- s-own-troops (U-3ZFYSTONISS7QVXW) adds more state the next tick reads that the save (v3) leaves out: Formation.held, and each Player's fallen_at, fell_x, fell_y and the agent it switched to. Only dev/battle saves today, and it seats no players, so nothing is lost yet; slice 8 (s-battle-save) needs it.
