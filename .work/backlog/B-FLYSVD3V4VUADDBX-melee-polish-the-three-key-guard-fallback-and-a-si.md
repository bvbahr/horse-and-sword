---
created: 2026-12-20
---

# B-FLYSVD3V4VUADDBX Melee polish: the three-key guard fallback and a silent avatar's blows tested

## Why
TODO: the need or problem, and who has it.

## Done-when
- the guard falls back to the key pressed before the released one
- a test strikes a silent avatar and sees the blow judged by `hold_ms`

## Notes
From s-melee-in-client (U-57PWOSZSND7VL2EG):
- With three guard keys held, releasing the newest falls back to the first held in key order (`client/controls.pmr#guarded`), not to the one pressed before it; the guard can jump sideways for a frame.
- `room_test`'s silence test never strikes the silent avatar, so the claim that blows at it are judged after `hold_ms` is untested.
- Before anyone joins, a blow at an empty seat's avatar now lands up to `hold_ms` late; harmless, noted so no one takes it for a bug.
