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
awaiting: owner
awaiting_since: 2026-12-24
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
Hold: merged; the owner looks at the sizes, the start on large windows, small windows and the crosshair on drive-calls/2026-12-24f-ui-size

Merged. The owner is asked on the shelf's drive-calls/2026-12-24f-ui-size: the sizes, whether a large window starts larger by itself, what small windows offer, and whether the crosshair grows.

- The sizes and the words are content (content/render/options.json). A crosshair that keeps its size is a small change where it is drawn.
- A yes to starting larger: the kept file cannot tell a player who picked 100 % from one who never picked, since every save writes the size. Keep it only once picked, as the inverted pitch and the battle display are, and take the start from the window's height over 1080, down to the nearest size offered and held. Files saved before that hold 100 % as if picked. Pictures and benches at 4K must then name their size.
- A yes to a screen that scrolls before the playtest: B-OKKAZNC6PQCZLVJI.
- Then close, and tidy the worktree, the branch, its builds and the scratch folders ui-scale and ui-scale-review.

## Evidence
- Scales cleanly, pointer included: a second reader played the release client in a real window at 1280x720, 1366x768, 1600x900, 1920x1080 and 2560x1440; the sliders answer where they are drawn, and Tab and the arrows go through every row. Letters are baked at the size asked. The options screen's small letters are 16 pixels at 100 % and grow from there; the battle's soldier counts were 14 before this and still are (B-ZQCNMF2HXW3JLB7B).
- Tests: client/ui/layout_test.pmr and client/ui/options_test.pmr cover sizes other than 100 % and windows whose pixels are not their points; each new one was seen failing once.
- Holds after a restart, and a size the window cannot hold stays in the file while another option is changed. A window holds 125 % at 1600x900, 150 % at 1920x1080, 200 % from 2560x1440; below 1600x900 the row is left out.
- The same at 100 %: the roster, the battle HUD, the bitmap letters, the practice list, the controls card, and the options screen at 800x600 and 1280x720 differ in no pixel. **Not met by 25 pixels in the settlement mock-up**, where the line under the title was one pixel thinner at its right end by a rounding fault that this change mends. The owner is told on the sheet and may take it or not.
- Two reviews: the first found one medium (approved texts shortened) and four low; the second looked at the fixes and found nothing at medium or above.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: units become pixels only where the UI is drawn, where the letters are baked and where the pointer is read → D-5GSBB2TQV5VTDPVW
- [x] learning: a check that a screen fits its window must test the edges of its boxes; an edge through the middle of a pixel breaks on some window heights only → L-FJV43GP2F4LD7D65
- [x] learning: a real window can be clicked on this host with Xvfb and XTEST through ctypes → L-T3ZMOHZ5BIOQCF2Q
- [x] backlog: the game does not follow its window's size or pixel density in a run → B-7SEE7JC453X4R77R
- [x] backlog: an options body that scrolls → B-OKKAZNC6PQCZLVJI
- [x] backlog: a controls card that can grow at 1920x1080, and the battle's counts at 14 pixels → B-ZQCNMF2HXW3JLB7B
- [ ] backlog: a large window starts at a larger size, if the owner says yes on the sheet and it is not done here
