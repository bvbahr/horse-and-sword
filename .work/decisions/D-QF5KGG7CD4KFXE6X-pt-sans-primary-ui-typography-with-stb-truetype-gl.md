---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you are changing UI fonts, typography hierarchy, text measurement, glyph atlases, UTF-8 fallback, or the debug controls card
refs:
  - client/ui/font.pmr#FontAtlas
  - client/ui/font.pmr#parse_verified_ttf
  - client/ui/font.pmr#resolve_codepoint
  - client/ui/draw.pmr#text
  - client/ui/demo.pmr#DemoState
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
Standardize on PT Sans Regular and Bold (SIL OFL-1.1, content/render/fonts/PTSans-Regular.ttf and PTSans-Bold.ttf) as the primary UI typeface, rasterized on CPU through Pomar's bundled vendor/stb/truetype into a single-channel coverage atlas in client/ui/font.pmr and composited with light-on-dark coverage compensation in client/ui/draw.pmr. Enforce an explicit trust boundary before invoking stb_truetype (which disclaims bounds checking on malformed inputs) by verifying approved shipped font bytes and requiring complete printable ASCII coverage and valid cap-height metrics before packing. Normalize vertical sizing by measured 'H' cap height with optically centered baselines, subpixel horizontal placement paired with integer-snapped vertical stems, and precomputed kerning; treat text measurement as logical advance bounds matching layout wrapping rather than strict ink containment. Handle non-ASCII UTF-8 by iterating Unicode codepoints, normalizing common editorial punctuation to ASCII, and falling back unsupported codepoints to a single '?'. Keep the shipped 5x8 bitmap font (content/render/font.json and client/card.pmr) untouched for debug overlays and the controls card, and drop all unchosen A/B study fonts. This refines D-FSLXGLJL6DSV2CRN's earlier bitmap compact floor to the owner-approved TrueType optical hierarchy (primary rows and headings at 16 px with secondary chronicles and tooltips at 14 px).

## Why
Owner review selected PT Sans for its humanist clarity, scan speed, clean Regular/Bold contrast, lining tabular digits for HUD counters and market/roster tables, kerning, and tight wrapping down to 800x600. Using Pomar's bundled vendor/stb/truetype avoids adding external C dependencies while staying within -0.02 to +0.04 ms whole-frame delta of the 5x8 bitmap on identical screens on RTX 3080 Ti at 1920x1080 (PT Sans 0.97 / 1.33 / 1.89 ms vs 5x8 bitmap 0.99 / 1.34 / 1.85 ms across battle_hud / settlement / roster; 46 to 89 us UI CPU layout; max_rgb_diff = 0 on the uncovered 3D scene across Frame 0 and Frame 30). Verifying font bytes before calling stb_truetype satisfies the project's bad-content safety rule without bringing in a second native font parser, and keeping 5x8 isolated in client/card.pmr shields the minimal controls card and debug tools from UI font changes.

## Consequences
Future UI screens built on client/ui/layout.pmr and client/ui/draw.pmr inherit PT Sans Regular/Bold via client/ui/font.pmr by default, while --ui-font bitmap_5x8 remains available for fallback checks. Allowing arbitrary mod-pack TrueType files in the future will require replacing or extending the shipped-asset digest check with a bounds-checked font parser rather than feeding unvalidated bytes to stb_truetype. Full international script shaping or extended glyph ranges will require widening packed codepoint coverage or adding a shaping pass later without altering the layout contract.
