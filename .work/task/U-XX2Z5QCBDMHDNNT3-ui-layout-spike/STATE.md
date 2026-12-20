---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Pure Pomar 2-pass flex layout engine (client/ui/layout.pmr) supports Fixed/Fit/Grow/Percent sizing, Clay water-filling grow and shrink, mid-pass text wrapping, alignment, borders with between-children dividers, scrollable clipped containers, floating z-indexed anchored overlays, and pointer hit-testing/click state with zero GL dependencies.
  - Comprehensive CPU unit tests (client/ui/layout_test.pmr) verify every layout, wrapping, floating, scrolling, and interaction invariant under mise run check.
  - Batched OpenGL 3.3 2D UI renderer (client/ui/draw.pmr) renders SDF rounded rectangles, borders, crisp bitmap font atlas text, custom medieval widgets, and nested scissor clips after post-processing without breaking existing rendering or performance.
  - Interactive medieval UI spike demos (--ui-spike) render cleanly over the 3D world across 1920x1080, 1280x720, and 800x600 and are presented for owner review on a dert sheet.
---

# task/ui-layout-spike

## Purpose
Spike a Pomar-native Clay-inspired 2-pass flexbox UI layout engine, batched OpenGL 3.3 2D renderer, and interactive medieval UI demos.

## Scope
In:
- Pure Pomar 2-pass Clay-inspired flexbox layout engine (`client/ui/layout.pmr`) with zero GL/SDL dependencies: `Fixed`/`Fit`/`Grow`/`Percent` sizing, iterative water-filling grow and water-draining shrink, mid-pass word/newline text wrapping, alignment, borders with `between_children` dividers, scrollable clipped containers, z-indexed anchored floating overlays with viewport clamping and pointer capture, and immediate-mode hit-testing (`hovered`/`pressed`/`clicked`/wheel scroll).
- Comprehensive CPU unit test suite (`client/ui/layout_test.pmr`) running under `mise run check`.
- Batched OpenGL 3.3 2D UI renderer (`client/ui/draw.pmr`) using instanced SDF quads for rounded rectangles, borders, crisp bitmap font atlas text (reusing `card::Font` / `font.json`), custom medieval widget callbacks, and nested scissor stacks.
- Optional `--ui-spike <battle_hud|settlement|roster|cycle>` demo driver (`client/ui/demo.pmr`) overlaid cleanly after post-processing, with interactive mouse/scroll support in Play mode and deterministic scripted states in `--shots`/`--bench`, rendered across 1920x1080, 1280x720, and 800x600 on a dert review sheet.

Out:
- Replacing the existing controls card, prompt, or crosshair (keep current behaviour 100% untouched when `--ui-spike` is omitted).
- TrueType font rasterizer (`stb_truetype`), text-input IME/editing, or full Nuklear widget catalogue (design `measure_text` and `Custom` hooks so those drop in cleanly later).
- Campaign/battle gameplay logic changes or network protocol changes.

## Context & constraints
- `D-IOSZ6IHYW35NDQXJ`: Pomar is the game's language; writing the UI engine directly in Pomar avoids C/C++ glue, leverages Pomar arenas (zero-free per-frame scratch + persistent UI state arena), and fits `D-OXAJUIKOOHG66WDQ` (future player UI mods) cleanly.
- `L-SRB5OQJZGYQRVMMU`: 2D UI renders after the 3D post-process pass directly onto framebuffer `0` so colours stay exact without tonemapping/grading distortion.
- `client/stage.pmr` already polls SDL3 mouse position/buttons/scroll and draws 2D overlays (`sights`, `card`, `prompt`) right after `renderer.draw` and before `Shots` `gl::read_rgb` and `sdl3::swap`.
- Must stay compliant with `pomar check . --deny-warnings`, `pomar fmt --check .`, `toolchain/check-line-starts.sh` (no lines starting with `-` or `&`), and `reuse lint`.

## Next
Close task `U-XX2Z5QCBDMHDNNT3` after committing this finalized state, merge onto `main` via PR, and mark `ui-layout-spike.ask.json` applied.

## Evidence
- `client/ui/layout.pmr`, `client/ui/layout_test.pmr` (17 CPU suites), and `client/ui/demo_test.pmr` (2 suites, including a 10-width demo breakpoint sweep across `800..1920` px): pure Pomar 2-pass Clay-inspired flex layout engine (zero GL/SDL deps) covering Fixed/Fit/Grow/Percent sizing, X/Y water-filling grow & water-draining shrink, cross-axis clipped Grow overflow preservation, mid-pass word/newline text wrapping, empty-text/negative-viewport contracts, outer borders + `between_children` dividers, nested boundary-chaining scroll routing, floating forward-ref/missing/cycle fallback, passthrough hover vs click/wheel isolation, duplicate-ID detection + scoped IDs + bounded scroll eviction, and zero-sliver fractional pixel scissors. All 39 core + 38 client = 77 tests pass under `mise run check` after merging `origin/main` (`--deny-warnings`, `pomar fmt`, `reuse lint`, `dp check`).
- `client/ui/draw.pmr`, `client/card.pmr`, and `client/render.pmr`: batched OpenGL 3.3 instanced quad renderer (`UiRenderer`) packing `card::Font` into a `GL_R8` (`gl::RED8` in Pomar) glyph atlas, rendering SDF rounded rectangles, per-corner asymmetric borders, crisp pixel-snapped text with drop shadows, fixed-capacity bevelled bars, nested scissor clips, and `Custom` widget callbacks directly onto framebuffer 0 with explicit GL pass-entry (`render.pmr`) and pass-exit (`draw.pmr`) state contracts. Multi-frame hardware RTX 3080 Ti verification (`gritty_lowfi`, shadows enabled, `1920x1080`) proved pixel-identical 3D rendering (`max_rgb_diff = 0`) at Frame 0 and Frame 30 across `render_bench` vs `battle_hud` and `building_grammar` vs `battle_hud` / `settlement`.
- `client/ui/demo.pmr`, `client/stage.pmr`, `client/main.pmr`: three interactive medieval UI dev fixtures (`battle_hud`, `settlement`, `roster`, plus `cycle`) explicitly documented as an isolated visual-verification fixture behind `--ui-fixture` (renamed from `--ui-spike` per owner feedback), with Play-mode mouse/wheel isolation (`stage::Moment.ui_owns_mouse`, suppressing `asks.strike`, `asks.guard`, camera zoom, mouse-look, and cursor-aimed `March`), HiDPI pointer scaling, discrete click delivery, and focus-loss cancellation. Verified hosted-battle Play-mode fixture runs and full `mise run smoke` pass.
- Post-B1 matched alternating RTX 3080 Ti benchmarks (`1920x1080`, `gritty_lowfi`, 4x MSAA, release build, 2 alternating baseline/UI pairs per scenario after GPU warmup; UI averages report mean measured CPU layout + draw-submission time across all UI frames — UI GPU execution is not isolated by the 3D GPU query — while whole-frame p50/FPS come from the post-warmup bench frames):
  - `battle_hud` on `render_bench` (5,000 agents; 3,780 bench / 3,841 UI frames): UI mean CPU `22.5–23.0 us` layout + `36.4–36.6 us` draw submit (`~0.059 ms`); matched whole-frame p50 `0.59–0.65 ms` baseline -> `0.69–0.71 ms` (`+0.04 to +0.12 ms`; `1,407–1,449 fps` p50).
  - `settlement` on `building_grammar` (89 agents; 2,100 bench / 2,161 UI frames): UI mean CPU `46.5–47.8 us` layout + `52.9–54.3 us` draw submit (`~0.101 ms`); matched whole-frame p50 `0.82–0.83 ms` baseline -> `0.93 ms` (`+0.10 to +0.11 ms`; `1,073 fps` p50).
  - `roster` on `art_showcase` (1,270 agents; 900 bench / 961 UI frames): UI mean CPU `46.9–54.5 us` layout + `54.7–61.9 us` draw submit (`~0.102–0.116 ms` for 14 overflowing rows); matched whole-frame p50 `1.62–1.71 ms` baseline -> `1.73–1.74 ms` (`+0.02 to +0.12 ms`; `574–579 fps` p50).
- Visually verified all 9 refreshed renders (`battle_hud`, `settlement`, `roster` x `1920x1080`, `1280x720`, `800x600`, plus `battle_hud` at `1100x720`), published refreshed dert review sheet marked `reviewed` (`http://10.11.1.21:8766/_/s/rkdcnsbmio`, shelf commit `6a72937`, digest `c97365f47fdf6ea4`, review report `http://10.11.1.21:8766/_/s/iku76vxw6m`), and applied all owner answers.

## Harvest
- [x] decision: Pomar-native Clay-inspired UI layout engine, batched GL3 renderer, and isolated `--ui-fixture` harness → `D-FSLXGLJL6DSV2CRN`
- [x] learning: Terminal 2D UI overlay passes must enforce an explicit GL pass-boundary state contract and own Play-mode mouse input → `L-EXCZ35LZGPDHLYZV`
- [x] backlog: Add user-configurable UI scale factor for 1440p, 4K, and HiDPI displays → `B-JCH5T5E7JDEH53UN`
- [x] backlog: A/B compare Intel One Mono against an improved bitmap face in UI fixtures → `B-CE4EMWHQVIJZWTNL`
- [x] backlog: Wire first real in-game UI screen with Nuklear-inspired widgets, keyboard focus, and two-side inventory hold layout → `B-UXGKQZQJBMIIQEPV`

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 landed pure Pomar Clay layout engine and 9 CPU unit test suites (`client/ui/layout.pmr`, `client/ui/layout_test.pmr`)
- 2026-12-20 landed batched OpenGL 3.3 UI renderer and font atlas (`client/ui/draw.pmr`, `client/card.pmr`)
- 2026-12-20 landed interactive medieval UI spike demos (`battle_hud`, `settlement`, `roster`, `cycle`) and `--ui-spike` CLI flag (`client/ui/demo.pmr`, `client/stage.pmr`, `client/main.pmr`)
- 2026-12-20 polished multi-resolution demo layouts across 1920x1080/1280x720/800x600, verified smoke & RTX 3080 Ti benchmarks (22–64 us layout, 29–56 us draw), and published dert review sheet (`http://10.11.1.21:8766/_/s/rkdcnsbmio`)
- 2026-12-20 ran read-only `gpt-6.3-astra` review (`http://10.11.1.21:8766/_/s/iku76vxw6m`); fixed GL pass-boundary state restoration (`render.pmr`, `draw.pmr`), Play-mode input isolation & HiDPI/discrete pointer handling (`stage.pmr`, `main.pmr`, `demo.pmr`), and layout edge cases (off-axis clipped Grow, passthrough click isolation, nested scroll chaining, duplicate-ID/bounded-scroll tracking, floating fallback, fractional empty scissor, asymmetric border radius, empty-text/negative-viewport normalization)
- 2026-12-20 expanded UI regression coverage to 17 `layout_test.pmr` suites + 2 `demo_test.pmr` suites (38 client tests total, including 10-width demo breakpoint sweep 800..1920) and polished `demo.pmr` (measured balance-bar clearance, 16px compact legibility floor, 14 overflowing roster units, row-aligned scroll priming, fixed-capacity bar ticks, same-frame stock/cargo trade, real tabs, non-redundant tooltips, isolated dev-fixture header)
- 2026-12-20 docked battle_hud, settlement, and roster hover tooltips into unobstructed panel bays via `FloatingAttach.Element` and visually verified all 9 multi-resolution renders plus 1100x720 intermediate width
- 2026-12-20 re-verified RTX 3080 Ti multi-frame GL pixel identity (`max_rgb_diff = 0` at Frame 0 and Frame 30), matched alternating RTX 3080 Ti benchmarks (`+0.02 to +0.12 ms` whole-frame p50), and `mise run smoke` (`104.7s`); refreshed all 9 WebP renders and marked `http://10.11.1.21:8766/_/s/rkdcnsbmio` reviewed (shelf commit `6a72937`)
- 2026-12-20 received owner answers on `ui-layout-spike.ask.json` (`merge-foundation`, `add-ui-scale`, Intel One Mono vs bitmap A/B, real-screen-first + two-side inventory layout) and renamed `--ui-spike` to `--ui-fixture`
- 2026-12-20 merged `origin/main` (`732aba0`) into `ui-layout-spike`, updating Play-mode UI mouse isolation to also suppress held mouse-button guard (`asks.guard`) alongside `asks.strike` and cursor-aimed `March`
- 2026-12-20 phase execute → finalize
- 2026-12-20 harvested structural decision `D-FSLXGLJL6DSV2CRN`, learning `L-EXCZ35LZGPDHLYZV`, and backlog items `B-JCH5T5E7JDEH53UN`, `B-CE4EMWHQVIJZWTNL`, `B-UXGKQZQJBMIIQEPV`
