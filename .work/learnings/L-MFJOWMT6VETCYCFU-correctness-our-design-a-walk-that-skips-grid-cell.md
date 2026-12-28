---
date: 2026-12-27
read_if:
  - you skip cells or bodies of the grid by distance, or rely on f32 places on a wide field
refs:
  - core/battle/sim.pmr#Beside
---

# L-MFJOWMT6VETCYCFU Correctness (our design): a walk that skips grid cells by float geometry needs slack that grows with the coordinate

## Observation
The walk first skipped a neighbouring cell when the agent stood more than reach + 1 mm from that cell's edge. Fields go up to 100 km, and at 82.5 km f32 places are 8 mm apart, so a body 0.797 m away fell in the next cell while the edge seemed 0.800 m off. Review found it. The slack now grows with the coordinate (1e-6 of it, about four times the rounding).

## Why it matters
A walk that skips cells or bodies by float geometry must allow for the rounding at the largest coordinate the content allows, not at the scenarios we bench. Otherwise it changes the outcome only on big fields, where no bench looks.
