---
date: 2026-12-28
read_if:
  - you convert f32 radians loaded by poses::Turn.read back into f64 degrees or validate pose angles against +/-360 deg
refs:
  - core/shapes/poses.pmr#Turn.read
  - dev/fit_arms/math3.pmr#rad32_to_deg64
---

# L-O2NXIHSLQ7GMAQW4 Canonicalize exact +/-360 deg f32 pose radians without clamping out-of-range inputs

## Observation
An exact `±360.0` degree turn read into `f32` radians by `core/shapes/poses.pmr#Turn.read` rounds slightly above `2 * pi` in `f64` (to roughly `±360.00001` degrees), causing strict `[-360.0, 360.0]` validators downstream to reject valid loaded poses. Meanwhile every smaller `f32` angle stays strictly below `2 * pi`, and every larger `f32` radian represents an out-of-range value.

## Why it matters
Tools that inspect or refit loaded `poses::Turn` values in `f64` should canonicalize only the exact `±360` degree `f32` radian sentinel (as in `dev/fit_arms/math3.pmr#rad32_to_deg64`) rather than clamping or widening the validation bound, so valid `±360` degree poses round-trip cleanly while genuinely out-of-range and non-finite inputs remain rejected. This stops applying if `poses::Turn` stores `f64` radians or degrees directly.
