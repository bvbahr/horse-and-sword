---
date: 2027-01-01
read_if:
  - you test what the game does when its window loses or regains the focus
refs:
  - client/main_linux_test.pmr
---

# L-GICWKZOBKD3VNUE6 SDL's offscreen video moves the focus between windows, so a test can have another window in front

## Observation
With SDL's offscreen video driver a second window that is hidden and shown takes the keyboard's focus from the first, and gives it back, as on a desktop. No window manager, display server or virtual display is needed for it.

## Why it matters
What hangs on the focus can be tried in the ordinary tests. What the driver does not show is the order in which a real system tells of focus, motion and clicks: that takes the trials on X11, Wayland and the Windows runner (gpc21:/opt/coding/share/horse-and-sword/window/behind-trial).
