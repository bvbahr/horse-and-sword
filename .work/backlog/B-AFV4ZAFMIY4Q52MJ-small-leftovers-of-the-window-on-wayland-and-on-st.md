---
created: 2026-12-31
---

# B-AFV4ZAFMIY4Q52MJ Small leftovers of the window on Wayland and on stacked displays

## Why
Small things that trying the window on Windows and Wayland left, none of which keeps anybody from playing:

- At 150 % on Wayland one row or column of pixels is short where a side is no whole number of the desktop's units.
- At 200 % the last pixel of a checkbox does not take a click.
- A scaled Wayland desktop without libdecor shows a blurred picture, as before.
- A scaled Wayland desktop that cannot hold the mouse gives a window in which looking around stops at the screen's edge, where X11 went on. SDL does not tell.
- On displays stacked above each other a window of a given size, larger than the room, may be moved down though its title bar could be reached on the upper one.

## Done-when
- Each is mended, or dropped because nobody met it by the first evenings over the internet

## Notes
- The tools the window was tried with, and what their container held: gpc21:/opt/coding/share/horse-and-sword/window/trial-tools/README.md
