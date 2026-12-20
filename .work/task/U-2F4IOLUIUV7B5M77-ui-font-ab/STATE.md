---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Evaluate Intel One Mono against an improved bitmap face across battle_hud, settlement, and roster at 1920x1080, 1280x720, and 800x600 on a dert comparison sheet.
  - Keep the 5x8 bitmap font available for debug and controls, and document any baseline, advance/kerning, or non-ASCII fallback decisions alongside the chosen rasterizer/atlas path.
---

# task/ui-font-ab

## Purpose
A/B compare Intel One Mono, an improved crisp 8x14 bitmap font, and readable SIL OFL proportional face(s) against the 5x8 baseline across all three UI fixtures at 1920x1080, 1280x720, and 800x600, while keeping the 5x8 bitmap font for debug and controls.

## Scope
In:
- Unified pure-CPU UI font/atlas loader and measurement module (`client/ui/font.pmr`) supporting:
  1. `bitmap_5x8` — existing `card::Font` (`content/render/font.json`, untouched baseline & kept for debug/controls).
  2. `bitmap_8x14` — original crisp proportional-advance 8x14 pixel bitmap (`content/render/font_ui_bitmap.json`) with true descenders, tabular digits, and 1px bold option.
  3. TrueType (`vendor/stb/truetype`, built into Pomar 0.1.2) with 2x1 oversampled `GL_R8` multi-size atlas packing, `'H'` cap-height optical normalization, optical vertical baseline centering, subpixel horizontal positioning with integer-snapped Y stems, cached 95x95 kerning table, 2 weights (`FONT_REGULAR`/`FONT_BOLD`), and UTF-8 / non-ASCII fallback across three SIL OFL-1.1 study faces: `intel_one_mono` (Intel One Mono V1.5.0), `pt_sans` (warm humanist proportional sans with tabular lining digits), and `pt_serif` (sturdy screen book serif).
- Batched GL3 UI renderer support (`client/ui/draw.pmr`) for both crisp 1-bit `GL_NEAREST` bitmap glyphs and antialiased `GL_LINEAR` TrueType coverage glyphs in the same instanced shader, wired behind `--ui-font <face>` on `--ui-fixture`.
- Headless CPU tests (`client/ui/font_test.pmr`, expanded `client/ui/demo_test.pmr`) covering all 5 faces across 10 widths (800..1920), UTF-8 fallback, kerning, and baseline metrics; matched RTX 3080 Ti renders (3 screens x 3 resolutions + zoomed legibility crops), multi-frame GL pixel-identity check, benchmarks, and a `dert` A/B review sheet.

Out:
- Changing `client/card.pmr` (keeps 5x8 bitmap font untouched for debug and controls card).
- Committing unchosen study fonts permanently to `main` (unchosen A/B TTFs are dropped once the owner selects the winning typography on the review sheet).
- Complex text shaping (HarfBuzz/RTL/ligatures) or user-configurable UI scale factor (`B-JCH5T5E7JDEH53UN`).

## Context & constraints
- `D-FSLXGLJL6DSV2CRN`: Pomar-native Clay-inspired UI layout engine & GL3 renderer; `--ui-fixture` stays an isolated dev/visual-verification fixture.
- `L-EXCZ35LZGPDHLYZV`: GL pass-boundary state contract and Play-mode mouse ownership must remain intact.
- Pomar 0.1.2 already ships `vendor/stb/truetype` (`stb_truetype.h` + `stb_rect_pack.h`) with zero new C dependencies.
- All third-party study fonts use SIL `OFL-1.1` with explicit `REUSE.toml` attribution and `LICENSES/OFL-1.1.txt`.

### Origin
Promoted from backlog: B-CE4EMWHQVIJZWTNL A/B compare Intel One Mono against an improved bitmap face in UI fixtures

### Why
Owner review of ui-layout-spike (typography-next: ab-proportional-vs-bitmap) asked for a visual A/B comparison across the three UI fixtures before committing to a font backend, specifically pointing to Intel One Mono (https://github.com/intel/intel-one-mono/releases, SIL OFL) as a highly legible face that may fit the game's aesthetic while keeping the 5x8 bitmap font for debug and controls.

### Done-when
- Evaluate Intel One Mono against an improved bitmap face across battle_hud, settlement, and roster at 1920x1080, 1280x720, and 800x600 on a dert comparison sheet.
- Keep the 5x8 bitmap font available for debug and controls, and document any baseline, advance/kerning, or non-ASCII fallback decisions alongside the chosen rasterizer/atlas path.

### Notes
Origin: ui-layout-spike.ask.json (typography-next = ab-proportional-vs-bitmap; owner pointer https://github.com/intel/intel-one-mono/releases).


## Next
Await owner review and selection on the `dert` A/B sheet (`http://10.11.1.21:8766/_/s/psf5fdhqc7`), then set the winning primary UI font, drop unchosen study TTFs (and `REUSE.toml` entries), record the typography decision, and finalize.

## Evidence
- Staged original crisp 8x14 proportional-advance bitmap font (`content/render/font_ui_bitmap.json`, visually verified 95-glyph proof) and three SIL OFL-1.1 TrueType study families (`IntelOneMono` V1.5.0, `PTSans`, `PTSerif` Regular + Bold in `content/render/fonts/`), with `LICENSES/OFL-1.1.txt` and `REUSE.toml` passing `reuse lint` (544/544).
- Implemented pure-CPU `client/ui/font.pmr` supporting `bitmap_5x8` (untouched `card::Font` baseline), `bitmap_8x14` (original proportional bitmap + crisp 1px bold), and TrueType (`vendor/stb/truetype` 2x1 oversampled `1024x1024` `GL_R8` atlas, `'H'` cap-height optical normalization, optical baseline centering, subpixel-X with integer-Y stems, cached 95x95 kerning table, UTF-8 punctuation normalization + `'?'` fallback); wired into `client/ui/draw.pmr`, `client/ui/demo.pmr` (3-level Regular/Bold hierarchy), and `--ui-font` in `client/main.pmr`.
- Added `client/ui/font_test.pmr` (all 5 presets load/pack, `'H'` cap-height normalization, baseline/quad bounds, kerning, tabular digits, UTF-8 fallback) and expanded `client/ui/demo_test.pmr` to sweep all 5 real font presets across 10 widths (800..1920) x 3 screens (`mise run check` passed: 39 core + 42 client = 81 tests, 0 warnings, `dp check` ok, `reuse lint` 544/544).
- Visual inspection polish: replaced `AlegreyaSans` (whose `0.151 em` narrow space and oldstyle digits cramped UI buttons/tables) with `PTSans` (`0.253–0.267 em` space, tabular lining digits, `kern` + `GPOS`, SIL `OFL-1.1`); enabled subpixel-accurate horizontal glyph placement (`align_to_integer = 0`) for 2x1 oversampled TrueType faces while keeping integer-snapped Y stems; tightened compact `settlement_left_pane` spacing so `800x600` tooltips clear `GRANARY` on all 5 faces.
- Hardware RTX 3080 Ti verification (`1920x1080`, release build):
  - Multi-frame GL pixel-identity check (`render_bench`, uncovered 3D center `x=500..1400, y=220..760` at Frame 0 and Frame 30): `max_rgb_diff = 0` for both `intel_one_mono` (`GL_LINEAR` TrueType) and `bitmap_8x14` (`GL_NEAREST`) vs no-UI baseline.
  - Matched 300-frame benchmarks (after 60 warmup): `render_bench` baseline `0.94 / 1.34 ms` (`1064 / 747 fps`); `battle_hud` UI `36.5–47.0 us` (`0.97–1.04 ms`, 963–1030 fps); `settlement` UI `62.9–104.9 us` (`1.33–1.36 ms`, 733–751 fps); `roster` UI `72.2–94.9 us` (`1.85–1.91 ms`, 523–540 fps) — TrueType adds `~0.00–0.05 ms` total frame delta vs `5x8` baseline.
  - `mise x -- mise run smoke`: PASSED (137.4s, exit 0; all render gates, controls card, host/client/resume checks green).
- Published `dert` A/B review sheet with 60 WebP captures (5 faces x 3 screens x 3 resolutions + 15 crisp 2x nearest-zoomed crops) at `/opt/coding/share/horse-and-sword/ui-font-ab/` (pushed `4e08b6f` to `origin/main`): `http://10.11.1.21:8766/_/s/psf5fdhqc7`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: UI primary typography, rasterizer/atlas architecture (`vendor/stb/truetype` vs pixel bitmap), baseline/kerning, and UTF-8 non-ASCII fallback (pending owner selection on `ui-font-ab.ask.json`)
- [ ] learning: Check TTF space advance (`>= 0.23 em`), lining tabular figures, and `align_to_integer = 0` subpixel-X placement when evaluating UI TrueType candidates in oversampled `stb_truetype` atlases

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 staged SIL OFL-1.1 study TTFs (`IntelOneMono` V1.5.0, `AlegreyaSans`, `PTSerif`), `LICENSES/OFL-1.1.txt`, `REUSE.toml`, and authored + visually proofed original crisp 8x14 proportional bitmap font (`content/render/font_ui_bitmap.json`)
- 2026-12-20 implemented unified UI font/atlas module (`client/ui/font.pmr`), updated GL3 shader/renderer (`client/ui/draw.pmr`), added 3-level Regular/Bold typography hierarchy (`client/ui/demo.pmr`), and wired `--ui-font` in `client/main.pmr`
- 2026-12-20 added `client/ui/font_test.pmr` and expanded `client/ui/demo_test.pmr` across all 5 real font presets x 10 widths (81 tests passing)
- 2026-12-20 visual inspection polish: swapped `AlegreyaSans` for `PTSans` (healthy word spacing + tabular lining digits), enabled subpixel-X positioning for 2x1 oversampled TrueType, and cleared `800x600` compact Settlement tooltip gap
- 2026-12-20 ran RTX 3080 Ti GL pixel-identity check (`max_rgb_diff = 0` at Frame 0 & 30), matched 300-frame benchmarks, `mise run smoke` (pass), and published `dert` A/B review sheet (`http://10.11.1.21:8766/_/s/psf5fdhqc7`)
