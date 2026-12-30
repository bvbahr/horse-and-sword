---
date: 2026-12-30
read_if:
  - editing 2-bone IK solvers, parallel transport, or limb pinning
refs:
  - core/shapes/poses.pmr#solve_pin
---

# L-NKZOABAAAPP4UWWG Avoid finite-width cutoffs in analytical 2-bone IK transport and span projection

## Observation
Two independent finite-width cutoffs in `poses::solve_pin` each caused ~400 mm elbow flips for sub-micron shoulder motion: checking `1 + cos_arc <= 1e-6` for minimum-arc transport created a ~0.56 mm boundary around the antipode, and substituting `rest_dir` for `dist <= 1e-6` flipped equal-bone spans across `1e-6 m` while `(reach - L) + L` canceled on tiny spans.

## Why it matters
Analytical IK must stay continuous across every representable nonzero input and confine fallbacks strictly to true point singularities. Scaling spans by `max_span > 1e-300`, using cancellation-free factored triangle projections with an exact `reach == 0` equal-bone branch, and computing minimum-arc transport via an f64 Householder bisector (`|u + v| > 1e-12`) eliminate finite-width discontinuities without trigonometry.
