---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are building, styling, or extending 2D UI screens, HUD overlays, widgets, responsive layout rules, or UI rendering
refs:
  - client/ui/layout.pmr
  - client/ui/draw.pmr
  - client/ui/demo.pmr
  - client/card.pmr
  - client/stage.pmr
  - client/main.pmr
---

# D-FSLXGLJL6DSV2CRN Pomar-native Clay-inspired UI layout engine, batched GL3 renderer, and isolated --ui-fixture harness

## Context
We needed a UI layout and rendering foundation without pulling C++ glue (such as Dear ImGui) into our Pomar codebase (D-IOSZ6IHYW35NDQXJ), while staying compatible with future mod-pack UI content and extension points (D-IXVTAKKSGLMVXCRF, D-OXAJUIKOOHG66WDQ) and keeping post-process 2D UI colours exact (L-SRB5OQJZGYQRVMMU). Task U-XX2Z5QCBDMHDNNT3 prototyped a pure Pomar Clay-inspired layout engine and batched OpenGL 3.3 renderer, underwent a read-only gpt-6.3-astra review and fix pass, and gathered owner decisions on dert sheet ui-layout-spike.ask.json.

## Decision
Standardize on the Pomar-native, Clay-inspired 2-pass flexbox layout engine in client/ui/layout.pmr (zero GL or SDL dependencies, arena-backed per-frame command list, cross-axis-safe water-filling grow/shrink, mid-pass text wrapping, nested boundary-chaining scroll routing, scoped IDs and bounded scroll state, and floating overlays) paired with the batched OpenGL 3.3 instanced SDF quad and GL_R8 glyph-atlas renderer in client/ui/draw.pmr (drawing onto framebuffer 0 after 3D post-processing). Keep the restrained gritty-lowfi medieval visual direction (dark iron/oak surfaces, brass selection cues, cream text, fixed-capacity segmented bars, 16 px primary legibility floor with density trimming below 1050 px width, refined for TrueType caption and chronicle hierarchy in D-QF5KGG7CD4KFXE6X). Retain client/ui/demo.pmr behind the opt-in --ui-fixture CLI flag explicitly as an isolated development and visual-verification fixture rather than production game content, keeping default client behaviour unchanged when omitted.

## Why
Writing the layout engine and renderer directly in Pomar eliminates C/C++ ABI glue, fits Pomar's arena lifetime model cleanly, and keeps overhead minimal: post-B1 matched alternating RTX 3080 Ti runs at 1920x1080 gritty_lowfi show +0.02 to +0.12 ms whole-frame p50 overhead (~59 to 116 us mean UI CPU layout plus draw submission) with pixel-identical multi-frame 3D rendering (max_rgb_diff = 0). Keeping --ui-fixture explicitly isolated honours D-IXVTAKKSGLMVXCRF by preventing inline fixture palettes and sample tables from masquerading as production mod content while preserving a fast visual and breakpoint regression harness.

## Consequences
Future real in-game UI screens and Nuklear-inspired reusable widgets build on client/ui/layout.pmr and client/ui/draw.pmr while loading validated tokens and data from content/. Any changes to layout or draw invariants should extend client/ui/layout_test.pmr and client/ui/demo_test.pmr, and --ui-fixture remains opt-in so non-UI runs allocate no overlay resources.
