---
phase: execute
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
Complete the focused review fix pass from `gpt-6.3-astra` (`http://10.11.1.21:8766/_/s/iku76vxw6m`): expand CPU and demo-breakpoint regression tests, polish demo staging and compact legibility, re-run multi-frame GL verification and matched RTX 3080 Ti benchmarks, and refresh and mark the dert review sheet `http://10.11.1.21:8766/_/s/rkdcnsbmio` reviewed.

## Evidence
- `client/ui/layout.pmr` & `client/ui/layout_test.pmr`: pure Pomar 2-pass Clay-inspired flex layout engine (zero GL/SDL deps) with 9 CPU test suites covering Fixed/Fit/Grow/Percent sizing, water-filling grow & water-draining shrink, mid-pass word/newline text wrapping, alignment, outer borders + `between_children` dividers, vertical scroll clipping & wheel clamping, floating z-order/anchoring/clamping/pointer-capture, hover/press/click + clipped hit rejection, and 1920x1080/1280x720/800x600 responsiveness. All 35 core + 28 client tests pass under `mise run check` (`--deny-warnings`, `pomar fmt`, `reuse lint`, `dp check`).
- `client/ui/draw.pmr` & `client/card.pmr`: batched OpenGL 3.3 instanced quad renderer (`UiRenderer`) packing `card::Font` into a `GL_RED8` glyph atlas, rendering SDF rounded rectangles, independent-edge borders, crisp pixel-snapped text with drop shadows, bevelled medieval bars, nested scissor clips, and `Custom` widget callbacks directly onto framebuffer 0.
- `client/ui/demo.pmr`, `client/stage.pmr`, `client/main.pmr`: three interactive medieval UI demos (`battle_hud`, `settlement`, `roster`, plus `cycle`) wired behind `--ui-spike`, rendering after 3D post-processing without altering default behaviour when omitted; verified full `mise run smoke` pass (111.4s).
- Offscreen RTX 3080 Ti benchmarks (`1920x1080`, `gritty_lowfi`, release build):
  - `battle_hud` on `render_bench` (5,000 agents, 3,841 frames): layout avg `22.4 us`, draw avg `28.6 us` (`~0.051 ms` total UI cost; `1,507 fps` p50).
  - `settlement` on `building_grammar` (2,161 frames): layout avg `63.9 us`, draw avg `55.6 us` (`~0.120 ms` total UI cost; `1,424 fps` p50).
  - `roster` on `art_showcase` (1,270 agents, 961 frames): layout avg `39.4 us`, draw avg `39.7 us` (`~0.079 ms` total UI cost; `634 fps` p50).
- Visually verified all 9 renders (`battle_hud`, `settlement`, `roster` x `1920x1080`, `1280x720`, `800x600`) and published dert review sheet: `http://10.11.1.21:8766/_/s/rkdcnsbmio` (shelf commit `37498f5`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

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
