---
date: 2026-12-27
read_if:
  - you animate horse braking, rearing or other battle-speed-dependent motion
refs:
  - client/idle.pmr#step_track_horse
---

# L-UKYQZ5SWCLH2U5RZ Time mounted animations that run at variable speed by the battle clock

## Observation
Horse stop-rearing detects sudden deceleration across rendered frames. When timed against wall-clock frame time in observer playback at 4x speed, every ordinary horse deceleration looked four times as hard and triggered false rears.

## Why it matters
Any visual trigger or animation derived from simulation velocity changes in a battle that can be watched faster or slower must use battle time (battle_s) rather than wall-clock time.
