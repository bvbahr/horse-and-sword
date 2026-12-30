---
date: 2026-12-29
read_if:
  - you write f64 numerical bounds, clamp or min/max intervals, or narrow f64 results to f32 in Pomar
refs:
  - core/battle/contact.pmr#round_up_f32
  - core/battle/contact.pmr#solve_lp_2d
---

# L-E4S4C4LRUIFMNGTP Pomar min/max swallows NaN and checked f32(f64) traps on finite values above MAX_F32

## Observation
Pomar compiles `min` and `max` as an ordered comparison that returns the second operand when either operand is NaN, silently swallowing NaN if an unguarded NaN lands in the first position. Separately, checked `f32(f64)` narrowing traps at runtime on finite `f64` values exceeding `MAX_F32` instead of saturating to infinity or `MAX_F32`.

## Why it matters
Conservative numerical bounds and interval solvers must explicitly check finiteness on intermediate values before feeding them into `min`/`max` or interval updates, and must clamp finite `f64` bounds against `MAX_F32` before narrowing to `f32` so wide-field or extreme inputs never trap or hide non-finite corruption. This stops being true only if Pomar changes `min`/`max` NaN semantics or adds saturating `f64`-to-`f32` conversion.
