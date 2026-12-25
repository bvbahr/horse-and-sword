---
status: accepted
date: 2026-12-25
read_if:
  - you change AI formation threat distance, focus selection, or heading oscillation hysteresis
refs:
  - core/battle/geometry.pmr#OccupiedBox
  - core/battle/geometry.pmr#threat_distance
  - core/battle/geometry.pmr#frontage_clearance
  - core/battle/company.pmr#step
  - core/battle/ai.pmr#decide_side
---

# D-RBO3HAGVEEIUFIWW Separate heading-invariant threat_radius from OBB frontage_clearance for AI threat selection

## Context
AI formations facing two nearby enemy formations oscillated periodically (e.g. ±22.8° every 5 s in army_personas) because threat-selection scoring used oriented-bounding-box frontage_clearance alongside a zero-margin flank threshold: rotating toward one foe shrank the OBB projection toward the other, making the unselected foe appear closer and triggering a pendulum flip.

## Decision
Separate heading-invariant threat distance from physical OBB contact clearance. Compute OccupiedBox.threat_radius as world-space RMS agent spread around the body centroid capped by the canonical packed half-diagonal, and use threat_distance for target selection and focus hysteresis while reserving frontage_clearance for physical contact and corridor overlap checks.

## Why
A world-space RMS radius capped by canonical dimensions is strictly invariant to heading rotations of either formation, breaking the geometric feedback loop at its root rather than masking it with oversized cooldown timers that would make formations sluggish against real flank attacks.

## Consequences
Any future threat-scoring or focus-switching rule must read threat_distance (or anchor_threat_distance) rather than frontage_clearance, while physical engagement, obstruction, and corridor-clearance checks continue to use frontage_clearance.
