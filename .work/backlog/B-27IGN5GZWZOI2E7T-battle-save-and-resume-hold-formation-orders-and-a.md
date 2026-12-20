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
- s-ai-side (U-A3R2HBEM74CYXXJN) adds more for the save: each Formation's seat and commander (the AI is commander -1), the AI's Commander.committed (a committed reserve stays in), and Room.outcome. Room.start is taken from session::standing at open, so a room opened on a resumed world would judge 'lost' against the resume-time numbers, while Commander.line_start reads the content's counts; the save must keep the start so both agree.
