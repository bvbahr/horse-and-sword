---
date: 2026-12-31
read_if:
  - you pick SDL's video driver, or open a window a second time in one run
  - you ask SDL whether the mouse is held or a display enlarged on Wayland
refs:
  - client/display.pmr#open
---

# L-4W2R4AMDVIB7KL3A SDL tries no second video driver once the first has started, and forgets its hints when an opening fails

## Observation
SDL 3.2.10 goes on to its next video driver only if the first cannot start; one that starts and then fails to make the window or its OpenGL ends the attempt. An opening that fails shuts SDL down, and with it go the hints that were set. `SDL_SetWindowRelativeMouseMode` returns true on Wayland also where the desktop refuses to hold the mouse. Under `SDL_VIDEO_WAYLAND_SCALE_TO_DISPLAY` an enlarged display says a pixel density of 1 and tells its enlargement as the content scale.

## Why it matters
Whoever picks a driver for the player must open a second time by themselves, and say the hints again before it. That looking around will stop at the screen's edge cannot be learnt before play. And whether a display enlarges takes two questions.
