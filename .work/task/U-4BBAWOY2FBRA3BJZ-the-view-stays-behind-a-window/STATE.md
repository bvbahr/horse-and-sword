---
phase: execute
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
The coder shows the fault with the real game on Linux, X11 and Wayland, then mends it there and prepares the Windows case for the lead to start.

## Evidence

## Harvest
