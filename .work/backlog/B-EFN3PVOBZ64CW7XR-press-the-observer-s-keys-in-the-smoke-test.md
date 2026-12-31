---
created: 2026-12-30
---

# B-EFN3PVOBZ64CW7XR Press the observer's keys in the smoke test

## Why
A key only a real window hears (the observer's P, R, N, T, -, =) can be tested without a display by hand: a dozen lines of Python over `libXtst` (`XTestFakeKeyEvent`, after `XSetInputFocus` on the client's window) pressed them in a client under xvfb, without `xdotool`. It was written for the battle clock (U-L57OCJLLB6FQK22P) and thrown away.

## Done-when
- `mise run smoke`, or a task beside it, presses the observer's keys in a client under xvfb and fails when one does nothing

## Notes
TODO
