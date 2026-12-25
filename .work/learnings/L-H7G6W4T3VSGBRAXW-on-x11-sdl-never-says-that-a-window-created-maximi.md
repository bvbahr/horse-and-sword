---
date: 2026-12-25
read_if:
  - you ask SDL whether a window is maximised, or open one that way
refs:
  - client/display.pmr#open_fitting
---

# L-H7G6W4T3VSGBRAXW On X11 SDL never says that a window created maximised is maximised; its size does

## Observation
Under xfwm4, SDL 3.2.10 on X11 never sets its maximised flag for a window that was created maximised, though the window manager maximises it and its size says so. A window manager that answers late is waited for inside SDL when the window is shown.

## Why it matters
Code that asks SDL whether its window came up maximised takes the wrong branch on X11. The window's size against the one it was asked for tells, but for a window manager that never maximises.
