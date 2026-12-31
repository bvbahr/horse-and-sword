---
date: 2026-12-30
read_if:
  - you want to know what a change costs a weak graphics card
refs:
  - content/bench/hosts.json
---

# L-IQDG4DGGZLUJTBTG rob1 has two weak graphics chips, and SDL_HINT_EGL_DEVICE=1 has the client draw on the Intel one

## Observation
rob1 has a Radeon and an Intel HD 530. The offscreen client draws on the Radeon unless SDL_HINT_EGL_DEVICE=1 is set. In a crush of 5,000 at 1920x1080 both take some 80 ms a frame, 25 times the RTX 3080 Ti, and what they gain by a change is not the same.

## Why it matters
gpc21's card hides what a weak card pays, and the owner's laptop cannot be reached from here. The Intel chip is the nearest stand-in for its graphics, though several times slower.
