---
date: 2026-12-24
read_if:
  - you need to prove that a slider, a click or a key works in the running client
refs:
  - client/main.pmr
---

# L-T3ZMOHZ5BIOQCF2Q The client can be played by a script in a real window on a virtual display

## Observation
The release client runs in a real window on a virtual display (Xvfb), and a small script that sends pointer and key events through XTEST with ctypes can drive it; no extra package is needed. It must be given a state folder of its own, or it writes to the player's file.

## Why it matters
It finds what offscreen pictures cannot: whether a slider answers where it is drawn, what a drag does before it is let go, and what the file holds after a restart.
