---
date: 2026-12-29
read_if:
  - you change formation velocity, arrival braking, or compensated sub-ULP formation stepping in core/battle/drill.pmr
refs:
  - core/battle/drill.pmr#step_formation
  - core/save/battle.pmr
---

# L-GLRTV6YICAOBH4LF Store exact formation velocity and scale arrival floor with local f32 position ULP

## Observation
Recovering formation velocity from finite differences of f32 coordinates quantizes velocity to position ULP divided by tick duration, which stalls or reverses slow braking near large valid field coordinates. Storing intended velocity directly, carrying compensated sub-ULP formation residuals validated by direction-specific f32 representability in saves, and scaling the terminal arrival speed floor with local f32 position ULP keeps slow braking monotonic up to the 100000 m field bound.

## Why it matters
Without exact intended velocity and direction-specific residual validation, eased arrival braking either freezes or reverses soldiers far from the origin and save/resume diverges or admits impossible residuals.
