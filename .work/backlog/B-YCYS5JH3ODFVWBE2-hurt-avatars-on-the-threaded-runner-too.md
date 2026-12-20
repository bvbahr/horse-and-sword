---
created: 2026-12-20
---

# B-YCYS5JH3ODFVWBE2 Hurt avatars on the threaded runner too

## Why
TODO: the need or problem, and who has it.

## Done-when
- a blow at an avatar lands the same on the threaded runner as on the single-threaded tick

## Notes
`core/battle/runner.pmr`'s `resolve` does not call `session::hurt_avatars`, so a host built on the threaded runner (M1 slice 9) would leave avatars unkillable; nothing seats avatars on it today. Found in U-WDUVTI55U5M7NN5V.
