---
date: 2026-12-23
read_if:
  - you route screening or flanking cavalry around friendly formations in core/battle/ai.pmr
refs:
  - core/battle/ai.pmr#compute_screen_order
  - core/battle/ai.pmr#footprint_fits_on_field
  - core/battle/geometry.pmr#segment_clears_box
---

# L-N3VLTBIOQHJM665U Clear friendly wing footprints with a two-stage outer-lane bypass and field-edge check

## Observation
Routing `ScreenFlank` directly toward a midpoint between wing ally and enemy flanker caused screening cavalry to cut across the rear corner of its own infantry wing. Adding only a single sideways bypass point introduced a second failure mode: once laterally clear, turning toward an interior midpoint dipped back inside the clearance band and bounced between headings, and clamping a bypass point without checking the full formation footprint parked cavalry half off the field on maps whose wing hugged the border.

## Why it matters
Whenever cavalry routes around a friendly block, check the direct segment against the friendly OBB, use a two-stage lateral-then-forward outer lane with hysteresis so wheeling cannot re-trigger stage one, and validate every bypass waypoint with `footprint_fits_on_field` so tight borders fall back cleanly instead of pinning the squadron at the map edge.
