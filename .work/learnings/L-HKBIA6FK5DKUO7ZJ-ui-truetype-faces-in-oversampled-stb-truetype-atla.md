---
date: 2026-12-21
read_if:
  - you are evaluating or swapping UI TrueType fonts, tuning stb_truetype atlas oversampling, or fixing cramped word spacing or uneven glyph spacing
refs:
  - client/ui/font.pmr
  - client/ui/font_test.pmr
---

# L-HKBIA6FK5DKUO7ZJ UI TrueType faces in oversampled stb_truetype atlases require healthy space advance, lining tabular digits, and subpixel-X placement

## Observation
During the ui-font-ab visual study, Alegreya Sans Bold exhibited an unusually tight space advance (0.151 em) and oldstyle proportional numerals, making multi-word UI button labels look run together and numeric table columns wobble vertically and horizontally; swapping to PT Sans (0.253 to 0.267 em space advance and lining tabular digits) fixed both immediately. Separately, passing integer horizontal alignment to stbtt_GetPackedQuad while packing 2x1 horizontally oversampled glyphs negated the subpixel precision of the horizontal oversampling and caused visible kerning jitter, whereas subpixel-X placement paired with integer-snapped Y stems kept inter-glyph rhythm smooth and horizontal strokes crisp.

## Why it matters
Any future TrueType UI font evaluation or mod-pack font replacement should assert readable word-space width and tabular digit width invariance in client/ui/font_test.pmr, and preserve align_to_integer = 0 horizontal quad placement with integer Y snapping whenever 2x1 horizontal oversampling is enabled in stb_truetype atlases.
