---
date: 2026-12-22
read_if:
  - you add a screen, menu or prompt that takes the keys or the mouse during a battle
  - you change how the strike or guard button is read
  - you add a wait before or within a battle
refs:
  - client/controls.pmr#Taken
  - client/stage.pmr#Moment
---

# L-P4JD5OHBVR25WTBW What is still held as a screen over the battle closes must stay the screen's until it is let go

## Observation
Holding the input back only while the screen is open is not enough. The strike and guard buttons are read as held, not as pressed, so the click that closes a screen draws a blow back in the very next frame, and Space, which also ticks a box, lifts the free camera.

## Why it matters
Every later screen over a running battle meets the same fault, and it does not show in shots or benches, which have no player's input. Two waits before a battle had it still after the rule was known, as each had to keep what was taken by itself. Hence the stage keeps it for all that it shows, and a new wait has only to hand on what it is given.
