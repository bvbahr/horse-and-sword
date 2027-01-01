---
status: accepted
date: 2027-01-01
read_if:
  - you change how or where the client pumps the window's messages, or poll SDL's events in a new place
  - the game stands still while somebody moves, sizes or opens the menu of its window on Windows
refs:
  - client/c/pump_windows.c#pmr_pump_run
  - client/pump.pmr
  - client/stage.pmr#show_with
---

# D-JPO7TNRHINOLNYEI The window's messages are pumped on a fiber, so the game goes on while Windows holds the window

## Context
The call that hands a program the press on its title bar, edge or window menu comes back on Windows only once the player lets go, since Windows runs a message loop of its own inside it. The game stood still meanwhile, the host heard nothing, and after 3 s the AI led the player's man.

## Decision
The messages are pumped on a second stack of the same thread, from which a timer that Windows' own loop runs goes back to the game. Every loop that shows a window pumps through the one place, and while the window is held the player's man does what he does under the open options. A run nobody plays (`--bench`, `--shots`) plays the same battle whether its window is held or not.

## Why
- The picture, the battle and the talk with the host all go on, for every loop that shows a window, and none of them is turned inside out for it.
- One thread, and no pomar code on the second stack: OpenGL, SDL and the game's state need no locks.
- What is held or pressed as the hold begins is let go, as a key let go in the open menu is never told to the program, and the man would walk on for good.

Not taken: whole turns from SDL's callbacks, as the frame loop has its state on its stack; only the talk, from there or from a thread of its own, as the picture would stand still and the frame's state would need locks; a frame of our own about the window, as it loses what Windows gives one.

## Consequences
- Where Windows gives no second stack or no timer, the game pumps as before and stands still in a hold.
- SDL's own message loop may be on only while the pump runs: a poll elsewhere would take the button's letting go from Windows' loop.
- The right button held on the title bar, and one of its buttons held, still stop the game: those loops run no timer.
- Only Windows can show that it works, so a change here is tried there with a real hold; the weekly run has none.
