---
created: 2026-12-20
---

# B-WDA3IJZQTZNOHIOK Give the AI an absent player's avatar, and players the engage order

## Why
TODO: the need or problem, and who has it.

## Done-when
- an absent player's avatar fights or keeps with its formation under the AI

## Notes
From s-ai-side (U-A3R2HBEM74CYXXJN):
- While the AI commands an absent player's formations, their avatar stands idle where it was: the AI steers no avatar.
- Done in slice/s-tactical-brain (U-EBKB7IFKA4A3N4F7, PR #8, 2026-12-23): players can now issue targeted Engage orders (`G` key, 3D banner/unit picking with nearest fallback, crimson tracking marker) over wire v16 (zero extra bytes per order). Only absent player avatar steering remains open here.
- M3 candidate: the owner left it out of M2 (drive-calls/2026-12-20h-after-m1, m2-scope).
