---
created: 2026-12-20
---

# B-JCH5T5E7JDEH53UN Add user-configurable UI scale factor for 1440p, 4K, and HiDPI displays

## Why
Owner review of ui-layout-spike (responsive-scaling: add-ui-scale) approved the unified 1050 px compact breakpoint and 16 px legibility floor and requested an explicit user-configurable UI scale factor so logical UI units scale comfortably on 1440p, 4K, and HiDPI displays.

## Done-when
- Logical UI layout coordinates and pointer input scale cleanly by a configurable UI scale factor without breaking pixel-snapped glyph crispness, scissor bounds, or the 16 px minimum legibility floor.
- Regression tests cover non-1.0 UI scale factors alongside non-1:1 window-to-drawable HiDPI coordinates.

## Notes
Origin: ui-layout-spike.ask.json (responsive-scaling = add-ui-scale).
