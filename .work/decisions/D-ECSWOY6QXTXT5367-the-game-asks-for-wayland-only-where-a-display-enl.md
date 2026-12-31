---
status: accepted
date: 2026-12-31
read_if:
  - you change which video driver the game's window opens with
  - you start the client on a virtual display, or in a container with a Wayland desktop
refs:
  - client/display.pmr#sharper_on_wayland
  - dev/smoke_run.py
---

# D-ECSWOY6QXTXT5367 The game asks for Wayland only where a display enlarges, and opens as SDL chooses when that fails

## Context
A desktop that enlarges what it shows enlarges an X11 window's picture too, so the game is blurred there. SDL takes X11 all the same under a Wayland desktop that cannot time a program's frames as it would like.

## Decision
A played run looks whether a Wayland display enlarges, and only then opens on Wayland. If that fails, it opens once more as SDL chooses. A desktop that enlarges nothing, a driver the player names, a connection a launcher hands over, and a Linux without libdecor are left to SDL.

## Why
- Where nothing is enlarged Wayland's picture is no sharper, and SDL's choice was made for the pacing of frames, which we have measured on no real card.
- SDL tries its next driver only when the first cannot start at all, not when it cannot make the window or its OpenGL. Without a second try our choice would take the game from somebody who could play it before.
- Without libdecor a desktop that draws no frames would leave a window that cannot be moved or closed.

## Consequences
- The look costs a few ms of each start under Wayland, and starts and ends SDL's video once before the window.
- A client on a virtual X11 display must name X11, or it leaves that display for the desktop's Wayland.
- No test covers the choice, since it needs a desktop; it was tried on two in a container.
