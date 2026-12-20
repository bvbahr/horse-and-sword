---
created: 2026-12-20
---

# B-CE4EMWHQVIJZWTNL A/B compare Intel One Mono against an improved bitmap face in UI fixtures

## Why
Owner review of ui-layout-spike (typography-next: ab-proportional-vs-bitmap) asked for a visual A/B comparison across the three UI fixtures before committing to a font backend, specifically pointing to Intel One Mono (https://github.com/intel/intel-one-mono/releases, SIL OFL) as a highly legible face that may fit the game's aesthetic while keeping the 5x8 bitmap font for debug and controls.

## Done-when
- Evaluate Intel One Mono against an improved bitmap face across battle_hud, settlement, and roster at 1920x1080, 1280x720, and 800x600 on a dert comparison sheet.
- Keep the 5x8 bitmap font available for debug and controls, and document any baseline, advance/kerning, or non-ASCII fallback decisions alongside the chosen rasterizer/atlas path.

## Notes
Origin: ui-layout-spike.ask.json (typography-next = ab-proportional-vs-bitmap; owner pointer https://github.com/intel/intel-one-mono/releases).
