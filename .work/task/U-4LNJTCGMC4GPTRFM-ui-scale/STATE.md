---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-24
success_criteria:
  - Logical UI layout coordinates and pointer input scale cleanly by a configurable UI scale factor without breaking pixel-snapped glyph crispness, scissor bounds, or the 16 px minimum legibility floor.
  - Regression tests cover non-1.0 UI scale factors alongside non-1:1 window-to-drawable HiDPI coordinates.
  - The player sets the size of the whole UI on the options screen, it holds after a restart, and pointer and keys still hit what is drawn
  - At the size of today every UI fixture picture is the same pixel for pixel
---

# task/ui-scale

## Purpose
On a 1440p or 4K screen the UI is drawn at the same number of pixels as on a small one, so it is too small to read from a chair. The owner asked for a size the player sets. It comes before the second playtest, where players bring screens of their own.

## Scope
In: one size for everything the UI draws (battle HUD, practice list, controls card, options screen, fixture), set on the options screen and kept with the player's other options.

Out: a new look or layout; the size of marks and banners in the world; a size of its own for each part of the UI.

## Context & constraints
- At the size of today nothing may look different: the owner has approved that look.
- The options screen must stay usable at every size it offers, on the smallest window the game is made for, or a player locks themselves out.
- The pull requests spectate-gate-races and fluid-formations wait for the owner and change client/main.pmr and client/controls.pmr; keep the change small there.

### Origin
Promoted from backlog: B-JCH5T5E7JDEH53UN Add user-configurable UI scale factor for 1440p, 4K, and HiDPI displays

### Why
Owner review of ui-layout-spike (responsive-scaling: add-ui-scale) approved the unified 1050 px compact breakpoint and 16 px legibility floor and requested an explicit user-configurable UI scale factor so logical UI units scale comfortably on 1440p, 4K, and HiDPI displays.

### Done-when
- Logical UI layout coordinates and pointer input scale cleanly by a configurable UI scale factor without breaking pixel-snapped glyph crispness, scissor bounds, or the 16 px minimum legibility floor.
- Regression tests cover non-1.0 UI scale factors alongside non-1:1 window-to-drawable HiDPI coordinates.

### Notes
Origin: ui-layout-spike.ask.json (responsive-scaling = add-ui-scale).


## Next
A coder builds it on the branch ui-scale. Then an independent review, and the owner looks at the sizes offered.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
