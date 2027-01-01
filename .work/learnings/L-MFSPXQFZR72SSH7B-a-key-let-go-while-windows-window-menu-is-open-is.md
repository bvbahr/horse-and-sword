---
date: 2027-01-01
read_if:
  - you read held keys on Windows, or after the window lost and got back the keyboard
  - you set an SDL hint that must hold whatever the player's environment says
refs:
  - client/c/pump_windows.c#pump_on
---

# L-MFSPXQFZR72SSH7B A key let go while Windows' window menu is open is never told to SDL

## Observation
An open window menu keeps the keys to itself: a key held as it opens and let go in it stays down for SDL, and so for the game, until it is pressed again. A mouse button let go in it is up for SDL all the same. Seen with SDL 3.2.10 under wine 10 and on Windows Server 2025.

A hint set by `SDL_SetHint` loses to a variable of the same name in the environment; only one set with override priority wins over it.

## Why it matters
A man told to walk as the menu opens walks on for good, so the keys are reset as a hold ends. And a mechanism that stands on a hint fails for the one player whose environment names it, where nobody will look.
