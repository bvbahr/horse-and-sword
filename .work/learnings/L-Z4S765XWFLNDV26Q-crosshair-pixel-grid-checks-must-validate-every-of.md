---
date: 2026-12-28
read_if:
  - changing client/crosshair.pmr validation or offered UI scales in client/ui/options.pmr
refs:
  - client/crosshair.pmr#under_at
  - client/crosshair.pmr#meets
  - client/ui/options.pmr#offered_sizes
---

# L-Z4S765XWFLNDV26Q Crosshair pixel-grid checks must validate every offered UI size with empty-box safe overlap

## Observation
Validating crosshair verdict strokes only at base UI scale misses half-pixel rounding collisions and odd arm-thickness asymmetry that appear at intermediate offered scales such as 1.5, and naive half-open rectangle overlap checks report false collisions when a zero-sized gap produces an empty box.

## Why it matters
Content validators for pixel-snapped HUD geometry should share the draw-time box rounding math, reject empty boxes in overlap checks, and run across every offered UI scale from options config while naming the failing sign, stroke, and scale on refusal. This stops holding only if HUD artwork becomes resolution-independent without integer pixel snapping.
