---
date: 2026-12-29
read_if:
  - you film clips of a hosted battle using an LD_PRELOAD clock-slowing library (slow.so)
refs:
  - client/main.pmr
  - client/stage.pmr#STEP_S
---

# L-TH57BEQUXYGI3A6S Set SLOW_FIRST=SLOW and SLOW_FROM=0 for uniform 30 fps slow.so clips

## Observation
Filming hosted runs with a clock-slowing library drops frames before the slowdown window begins whenever PNG encoding takes around 80 ms per frame, causing non-uniform timestamps in the resulting clip. Setting the slowdown factor from frame zero produces uniform 30.00 fps capture across the full clip.

## Why it matters
Unevenly spaced frames mimic walking stutter and invalidate visual or optical-flow smoothness checks on hosted comparison clips.
