---
date: 2027-01-01
read_if:
  - you read the mouse, its buttons or the wheel for the battle, or catch and free the cursor
  - you ask whether the player has the game in front of them
refs:
  - client/stage.pmr#Away
  - client/controls.pmr#put_cursor
---

# L-6MTYN4V6X7AUFLEC The game's window keeps the mouse caught when another comes in front, and only the keyboard's focus tells

## Observation
On X11, on Wayland and on Windows SDL leaves relative mouse mode on when another window comes in front, so a mouse that passes over what shows of the game still turned the view, by 22 to 75 degrees on Windows, and a blow drawn back was swung. Whether the window has the keyboard is what tells the two apart. The frame that finds the keyboard back can still carry motion and the click that were made elsewhere.

## Why it matters
Whoever reads the mouse for the battle on "caught" alone gives the man to a hand that is writing a message. The stage therefore takes the mouse and the keys from the battle while the focus is away and for the frame of the return.
