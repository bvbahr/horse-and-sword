---
date: 2026-12-21
read_if:
  - you are evaluating or swapping UI TrueType fonts, tuning stb_truetype atlas oversampling, or fixing cramped word spacing or uneven glyph spacing
refs:
  - client/ui/font.pmr#pack_truetype_slots
  - client/ui/font_test.pmr
---

# L-HKBIA6FK5DKUO7ZJ UI TrueType faces in oversampled stb_truetype atlases require healthy space advance, lining tabular digits, and subpixel-X placement

## Observation
During the ui-font-ab visual study, Alegreya Sans Bold exhibited an unusually tight space advance and oldstyle proportional numerals, making multi-word UI button labels look run together and numeric table columns wobble vertically and horizontally; swapping to PT Sans (wider word spacing and lining tabular digits) fixed both immediately. Separately, snapping packed quads to integer horizontal pixels while using horizontal oversampling threw away the oversampled subpixel precision and produced visible kerning jitter, whereas subpixel horizontal placement paired with integer-snapped vertical stems kept inter-glyph rhythm smooth and horizontal strokes crisp.

## Why it matters
Any future TrueType UI font evaluation or replacement should assert readable word-space width, unrounded tabular digit width invariance across weights and sizes, and real negative kerning effects in client/ui/font_test.pmr, and preserve subpixel horizontal quad placement with integer vertical snapping whenever horizontal oversampling is enabled.
