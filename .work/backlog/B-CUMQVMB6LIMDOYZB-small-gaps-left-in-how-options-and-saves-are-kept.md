---
created: 2026-12-25
---

# B-CUMQVMB6LIMDOYZB Small gaps left in how options and saves are kept

## Why
Small gaps left when the options came to be kept safely. None hurts a player today.

## Done-when
- Each line below is mended or dropped on purpose

## Notes
- Two clients that change an option within the same few milliseconds can lose one's change; client/player_key.pmr has a lock to copy.
- The look and flick shares are written even when the player never picked them, as the interface's size was before. It matters once their defaults change.
- Two hosts that save to one path share its unfinished file (core/save/disk.pmr, `Place.of`).
- Controls changed by a mod that bind the battle HUD or the options to a Shift key would act on Shift with Tab in the options.
- The mouse button held while the options screen opens and then moved onto a slider drags it.
- Whether a rename over a file that another client holds open fails on Windows has not been tried.
- From U-TV7QONJRF4TGHK2V and its review, 2026-12-25.
