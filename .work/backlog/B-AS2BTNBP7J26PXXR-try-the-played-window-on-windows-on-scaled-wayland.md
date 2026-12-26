---
created: 2026-12-25
---

# B-AS2BTNBP7J26PXXR Try the played window on Windows, on scaled Wayland and on a second display

## Why
A played window was made to fit the display on X11 under xfwm4 and with no window manager. Nobody has opened it on Windows, on Wayland, on a display with scaling or on a second display, and players may bring any of them.

## Done-when
- The played window has been opened, resized and closed on Windows, and on a Wayland desktop with scaling, with the picture, the pointer and the interface right

## Notes
From U-J6YUO5JNI74I3YRN and its review; client/display.pmr. What reading the code leaves in doubt:
- Under a window manager that never maximises, the window's frame hangs off the screen.
- The room is asked of the primary display, though the window may open on another, smaller one.
- At 4K, bars of more than 160 px either way start the interface at 175 % and not 200; a maximised window on Windows 11 comes close to it.
- A window given its size has no density flag, so a scaled desktop enlarges it.
- A remake of the targets that fails ends the battle.
