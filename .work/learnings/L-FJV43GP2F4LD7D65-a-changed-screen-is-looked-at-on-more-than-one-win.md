---
date: 2026-12-24
read_if:
  - you add a row to a screen or change a border, a groove or the shader that draws them
  - you test that a screen fits its window
refs:
  - client/ui/draw.pmr
  - client/ui/options_test.pmr
---

# L-FJV43GP2F4LD7D65 A changed screen is looked at on more than one window height, since an edge through the middle of a pixel breaks on some only

## Observation
A new row moves everything beside it by half a pixel when the panel's height turns from odd to even. An edge that then runs through the middle of a pixel is a tie, which a shader's rounding settles differently from pixel to pixel. The slider grooves lost their lines at 1080 lines and not at 720, and the same fault had long drawn one line of a mock-up with a notch that nobody saw.

A check that a screen fits its window can miss as much: a panel whose last text still fits can have its foot or its border outside.

## Why it matters
One window size, looked at as a whole, shows neither. Look at a changed screen at more than one window height, enlarged, and hold the edges of its boxes against the window, not only its words.
