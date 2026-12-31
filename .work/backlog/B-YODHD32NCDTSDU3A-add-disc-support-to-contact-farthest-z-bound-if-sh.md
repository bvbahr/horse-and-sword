---
created: 2026-12-29
---

# B-YODHD32NCDTSDU3A Add disc support to contact::farthest_z_bound if shield-reach validation is ever needed

## Why
`core/battle/reach.pmr` only checks `Part.Trunk` and `Part.Head` solids (which `core/battle/forms.pmr` always builds as oriented boxes), so `contact::farthest_box_z_bound` (`U-XX5PPAMCIH6FD7SI`) intentionally fails closed with `NotABox` on `solid.disc == true` (`Part.Shield`). If a future feature ever needs conservative Z-distance bounds against shield discs, disc support can be layered on cleanly without complicating box-only reach validation.

## Done-when
- Conservative `contact::farthest_z_bound` handles `solid.disc == true` with exact sub-threshold `thin.enter` radial evaluation (no `r_pad_sq` phantom hits on constant-XY grazing misses such as `(1, 2^-24, 0) -> (1, 2^-23, 1)` against a unit disc) and sound tilted-disc Q∩E maximization.

## Notes
Reference prototype (sound tilted-disc solver + constant-XY entry-plane partitioning) lived on branch `contact-farthest-z-bound` at `d98853fc`; the remaining constant-XY sub-threshold disc `r_pad_sq` padding issue is recorded in `astra` Verification Pass 1 (2026-12-29).
- astra Round 1 on U-XX5PPAMCIH6FD7SI noted two Low box-fuzz test nits in core/battle/contact_test.pmr: line 1989 regime-4 tilt sign always positive because trial % 6 == 4 is even (use (trial / 6) & 1), and lines 2029-2031 total_hits counts nonempty bounds rather than confirmed meets hits.
