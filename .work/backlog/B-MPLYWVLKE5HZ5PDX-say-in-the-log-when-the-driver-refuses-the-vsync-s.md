---
created: 2026-12-30
---

# B-MPLYWVLKE5HZ5PDX Say in the log when the driver refuses the vsync setting

## Why
`client/display.pmr` drops the answer when the driver refuses the asked-for vsync setting. A player who turns it on then sees tearing, or a card running flat out, with nothing in the log that says why. The rule in pomar 0.2.0 brought it to light, and the move there kept what the code did.

## Done-when
- A refusal is logged with SDL's reason, and the game goes on as it does now

## Notes
TODO
