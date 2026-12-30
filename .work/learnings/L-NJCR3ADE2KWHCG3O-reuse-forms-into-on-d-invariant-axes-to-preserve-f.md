---
date: 2026-12-29
read_if:
  - you write conservative or analytical bounds matching contact::meets or forms::into on axis-aligned or constant-offset inputs
refs:
  - core/battle/contact.pmr#farthest_box_z_bound
  - core/battle/forms.pmr#into
---

# L-NJCR3ADE2KWHCG3O Reuse forms::into on d-invariant axes to preserve FMA contraction parity with runtime meets

## Observation
Under Pomar release builds (see L-WGJOKQOQQFJ2IAEV), GCC may contract separate multiply-add expressions into FMA differently across open-coded dot products versus the shared helper `forms::into`. On axes where the offset coordinate contributes zero (`m2k == 0.0`), an open-coded `f32` dot product can disagree by 1 ULP with `forms::into` and flip exact slab-boundary membership against `contact::meets`.

## Why it matters
Analytical and conservative bounds that must agree with runtime `contact::meets` on distance-invariant axes should reuse `forms::into` directly rather than re-expressing the dot product inline, keeping exact boundary parity across debug and release builds without adding arbitrary slack. This stops being true only if release builds disable floating-point contraction globally.
