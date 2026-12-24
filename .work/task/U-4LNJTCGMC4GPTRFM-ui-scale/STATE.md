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
Built on the branch ui-scale (743f759) and reviewed: the scaling holds in a real window, nothing high. One fix round runs: the options screen keeps the texts the owner approved, the size row has a line of its own and is left out on a window that holds nothing above 100 %, a kept size is brought to one offered, and the largest size is proven to bake. Then one look at the fixes only, and a sheet for the owner with the sizes, the row left out on small windows, and the crosshair that grows too.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: units become pixels only where the UI is drawn, where the letters are baked and where the pointer is read; the letters are baked again for each size, so they stay crisp; at 100 % the sizes in between are still drawn from the nearest baked one, which keeps the look the owner approved
- [ ] learning: a check that a screen fits its window must test the edges of its boxes, not only its text
- [ ] learning: a real window can be clicked on this host with Xvfb and XTEST through ctypes
- [ ] backlog: the game does not follow its window's size or pixel density in a run; the size held must be found again there
- [ ] backlog: an options body that scrolls between a fixed title and foot, so that short windows can hold larger sizes
- [ ] backlog: start from the display's own scale; a controls card that can grow at 1920x1080
