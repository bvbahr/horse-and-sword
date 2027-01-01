---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - With another window in front the mouse turns nothing and picks no side for a blow, and both follow it again once the game is in front
  - Nothing jumps as the game comes back to the front, and the cursor is neither caught nor put anywhere while it is behind
  - Both are seen with the real game on X11, on Wayland and on GitHub's Windows runner, an independent review leaves nothing at medium or above, and mise run check passes on the merged code
---

# task/the-view-stays-behind-a-window

## Purpose
A player who answers a message in the middle of a battle finds their man facing as they left him. Today the game still counts the mouse as caught while another window lies in front of it, and a mouse that passes over what shows of the game turns the view: 11.7 degrees in one frame on Windows.

## Scope
In: what the mouse does to the view, the pick of a blow's side and the cursor while the game's window is not the one in front, in a played battle and in the observer, and the moment the game comes back.
Out: whether the battle stops or who leads the man meanwhile (the battle goes on, as under the open options); what the keys do, which SDL lets go as the keyboard leaves; the window held by its title bar (U-LLXCY56CCK3UAV5X); macOS.

## Context & constraints
- From B-A34IETQ5UANS3YLP. Seen in the last hold of the held window's trial (gpc21:/opt/coding/share/horse-and-sword/window/held-window-trial/run-53063329135.txt, yaw 101.7 before the press); GPT 6.3 astra rated it low (window/reviews/held-window-last.md there).
- `client/main.pmr#asked` decides whether the mouse looks, and catches and frees the cursor; `client/observer.pmr` has its own. Whether X11 and Wayland show the fault has not been tried.
- D-4K6OTUXIADVHFZEC (the mouse looks unless the cursor is freed), D-JPO7TNRHINOLNYEI (the window's messages are pumped on a fiber), L-QBJBT22UKJITZSYJ (a script's pointer on the Windows runner).
- U-BILHNLTHAI5356HU changes `client/main.pmr`, `client/served.pmr` and `client/prompt.pmr` at the same time and lands first: touch little there.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Landing, once the product's own Windows run has passed.

## Evidence
Bounds, trials, reports and pictures: gpc21:/opt/coding/share/horse-and-sword/window/behind-trial .
- The mouse, the keys and the wheel are taken from the battle while the game's window has not the keyboard's focus, in the frame of the return and in one that heard of a loss (`client/stage.pmr#Away`); the cursor is put nowhere meanwhile (`client/controls.pmr#put_cursor`).
- Passes of the mouse over the game behind turned the view, before and after the mend: on X11 by 171.6 degrees and 0, on labwc and sway by 36 and 0, on Windows by 22.5 and 75 and 0. The side of the blow changed before, never after. The observer's the same on X11, labwc and Windows; it was not tried on sway.
- Back by a click and by the switcher: off by 3 and 108 degrees on Windows before, 0 after; the next step of the mouse turns the view by its own worth. The click that brings the game forward struck in 8 of 8 on X11 before, in 0 of 30 after; a blow drawn back as the window goes behind was swung on Windows, and is put down now.
- The pointer stays where it is put and wears the system's arrow on all four. Windows: GitHub run 53105124073, 29 bounds held by the mended game, and the unmended shows the fault in both plays.
- Runs nobody plays are the same: nine pictures byte for byte, in front and covered, before and after; net:hash at tick 3600 0x38b19e54721abfb7.
- `mise run check` passed on 2cdbd715, with main merged in; the two tests fail without the mend.
- GPT 6.3 astra: three low, none above (window/reviews/view-behind-r1.md on the shelf). Mended: a window that came and went between two polls. Dropped: the guard starts anew between a wait and the battle, which needs the return in the very last frame of the wait; the click that brings the game forward also works a screen that lies open there, as in most programs.
- Not tried: a desktop where the focus follows the mouse, a display with a real graphics card, a Wayland seat without a keyboard, on which the mouse would stay taken.
- The product's Windows run passed on 2cdbd715: GitHub run 53105400013.

## Harvest
- [x] learning: L-6MTYN4V6X7AUFLEC, only the keyboard's focus tells that another window is in front
- [x] learning: L-GICWKZOBKD3VNUE6, SDL's offscreen video moves the focus between windows
