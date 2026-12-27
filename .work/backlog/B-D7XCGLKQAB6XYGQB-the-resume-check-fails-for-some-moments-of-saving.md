---
created: 2026-12-26
---

# B-D7XCGLKQAB6XYGQB The resume check fails for some moments of saving, by its own players

## Why
The check that a resumed battle goes on alike fails for some moments of saving on main: at tick 2456 with `--save-at 2455 --threads 4`, seen on 2026-12-26 at 2e3f76a. The battle is not at fault. The check's own players look for their foes in the grid, which still holds who fell in the last tick, and a grid is not saved. Whoever saves at another moment than the check does today goes looking for a fault that is not there.

## Done-when
- `save-resume --save-at 2455 --threads 4` passes

## Notes
- The contact trial has the cure: build the grid before the players choose (`play_tick`, branch contact-hits-trial, 79c0701).
- Saving at tick 1800 ends in a panic of the check, "the giving seat holds no soldier to give up".
