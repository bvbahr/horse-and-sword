---
date: 2026-12-30
read_if:
  - changing rest-state trunk_yaw jump detection or glide smoothing in client/glide.pmr
refs:
  - client/glide.pmr#step
---

# L-VTZZHMR4JHH2DM6V Bounded-speed rest-yaw jump threshold handles both hitch reversals and moving wraps

## Observation
Velocity prediction fails both when an 80 ms hitch coincides with a +180 to -180 deg/s reversal and when a moving sample precedes a 20 deg wrap jump, while an uncapped dt_s cap exceeds a 20 deg wrap on an 80 ms hitch.

## Why it matters
Clamping 3.5 * dt_s between 0.18 and 0.30 rad keeps 180 deg/s turning lag-free across 20/30/60 FPS, 80 ms hitches, starts, and reversals while gliding 20 deg wraps across any hitch below glide_s with zero extra state on Glide.
