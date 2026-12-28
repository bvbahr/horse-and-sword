---
created: 2026-12-28
---

# B-G6Y2D324XHD3KM2Y Make poses_test through-bend fixture CRLF-safe

## Why
The through-bend refusal fixture in `core/shapes/poses_test.pmr` (lines 21, 41, 645) and the corresponding test in `client/poses_test.pmr` match a literal LF across two lines of `poses.json`, so a CRLF checkout on Windows can panic in `changed()` before exercising validation.

## Done-when
- Through-bend refusal tests in `core/shapes/poses_test.pmr` and `client/poses_test.pmr` normalize line endings or use a single-line substitution so CRLF checkouts exercise validation without panicking.

## Notes
Low finding from independent `astra` Round 1 review of `task/shared-shape-readers` (`U-X7B4QGSF2ZI4HKES`, 2026-12-28).
