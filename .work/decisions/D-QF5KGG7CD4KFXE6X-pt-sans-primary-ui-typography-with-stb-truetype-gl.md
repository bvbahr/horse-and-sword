---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you are changing UI fonts, typography hierarchy, text measurement, glyph atlases, UTF-8 fallback, or the debug controls card
refs:
  - client/ui/font.pmr
  - client/ui/draw.pmr
  - client/ui/demo.pmr
  - client/card.pmr
  - client/main.pmr
  - content/render/fonts/PTSans-Regular.ttf
  - content/render/fonts/PTSans-Bold.ttf
  - content/render/font.json
  - REUSE.toml
---

# D-QF5KGG7CD4KFXE6X PT Sans primary UI typography with stb_truetype GL_R8 atlas and untouched 5x8 debug bitmap

## Context
Following the Pomar-native UI foundation (D-FSLXGLJL6DSV2CRN), task U-2F4IOLUIUV7B5M77 ran a five-way typography A/B study across battle_hud, settlement, and roster at 1920x1080, 1280x720, and 800x600 on dert review sheet ui-font-ab.ask.json, comparing the shipped 5x8 bitmap baseline, an original 8x14 proportional pixel bitmap, Intel One Mono (OFL-1.1), PT Sans (OFL-1.1), and PT Serif (OFL-1.1).

## Decision
Standardize on PT Sans Regular and Bold (SIL OFL-1.1, content/render/fonts/PTSans-Regular.ttf and PTSans-Bold.ttf) as the primary UI typeface, rasterized through Pomar's built-in vendor/stb/truetype into a single 1024x1024 GL_R8 atlas (6 canonical sizes 12..24 px across Regular and Bold, 2x1 horizontal oversampling, GL_LINEAR) in pure-CPU client/ui/font.pmr and drawn with pow(cov, 0.85) light-on-dark coverage compensation in client/ui/draw.pmr. Normalize vertical sizing by measured 'H' cap height with optically centered baselines, subpixel-X placement with integer-snapped Y stems, and precomputed O(1) 95x95 kerning tables. Handle non-ASCII UTF-8 by iterating Unicode codepoints, normalizing common editorial punctuation (em/en dashes, minus, curly quotes, NBSP) to ASCII, and falling back unsupported codepoints to a single '?'. Keep the shipped 5x8 bitmap font (content/render/font.json and client/card.pmr) completely untouched for debug overlays and the controls card, and drop all unchosen A/B study fonts from the repository.

## Why
Owner review selected PT Sans for its warm humanist clarity, effortless scan speed, clean Regular/Bold hierarchy, lining tabular digits for HUD counters and market/roster tables, full kerning, and tight wrapping down to 800x600. Using Pomar's bundled vendor/stb/truetype avoids adding C dependencies while adding virtually zero runtime cost on RTX 3080 Ti at 1920x1080 (battle_hud 0.97 ms, settlement 1.33 ms, roster 1.89 ms vs 0.94 ms no-UI baseline; max_rgb_diff = 0 on the 3D scene across Frame 0 and Frame 30). Keeping 5x8 isolated in client/card.pmr protects the minimal controls card and debug tools from font-loading regressions.

## Consequences
Future UI screens built on client/ui/layout.pmr and client/ui/draw.pmr inherit PT Sans Regular/Bold via client/ui/font.pmr by default, while --ui-font bitmap_5x8 remains available for fallback regression checks. Full international script shaping or extended glyph ranges (beyond printable ASCII plus punctuation normalization) will require extending the packed codepoint ranges or adding a shaping pass later rather than changing the layout contract.
