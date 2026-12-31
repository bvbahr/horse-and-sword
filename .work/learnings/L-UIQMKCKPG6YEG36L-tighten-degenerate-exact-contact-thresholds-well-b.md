---
date: 2026-12-28
read_if:
  - writing or tuning exact swept contact intersection solvers or near-degenerate fallback thresholds
refs:
  - core/battle/contact.pmr#meets
---

# L-UIQMKCKPG6YEG36L Tighten degenerate exact contact thresholds well below BOUND_EPS_M and evaluate at clipped entry

## Observation
In swept shaft-against-disc contact, evaluating a near-normal fallback threshold close to BOUND_EPS_M or sampling the shaft at t = 0 rather than the clipped interval entry thin.enter let grazing trajectories pass the exact query after the conservative prefilter had already rejected them.

## Why it matters
Under L-SAG26UYNULBIZRSI, a prefilter is only proven conservative when the exact solver cannot accept hits outside the prefilter's inflated envelope. Using a tight f64 threshold far below BOUND_EPS_M and evaluating degenerate branches at clipped thin.enter keeps exact queries and conservative bounds mathematically consistent.
