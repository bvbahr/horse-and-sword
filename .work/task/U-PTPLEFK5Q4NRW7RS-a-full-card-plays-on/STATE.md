---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A card that has no memory for the scene at the window's new size draws it at a smaller one, stretched to the window, and the battle goes on; the log says so once
  - A window made small again, or large again once there is room, is drawn at its own size as today
  - A card that refuses the vsync setting is named in the log with SDL's reason, and the game goes on as it does now
  - Each has a test that fails without the change, and runs nobody plays draw the same pictures as before
  - An independent review leaves nothing at medium or above, and mise run check passes on the merged code
---

# task/a-full-card-plays-on

## Purpose
A player who makes the window larger in the middle of a battle, with a card that is nearly full, is thrown out of it with an error. The battle could go on with a coarser picture.

## Scope
In: the scene's targets made anew for a window that changed its size, and the answer to the vsync setting, which is dropped.
Out: a card that has no memory for the first targets, at the start, where the game says so and ends. Memory for meshes, textures and shadows. Choosing a smaller scene because the card is late (D-2AMWX7FM7RTPTJS3), whose parts of the targets stay as they are.

## Context & constraints
- From B-342EFNECVYKE43CI and B-MPLYWVLKE5HZ5PDX. Found by reading, never seen.
- D-5MU2ALP7WVSC6ZMJ: the scene is made anew once the window's size has settled, and stretched until then. The old targets go before the new ones are made, as a 4K window's take half a gigabyte and a small card may not have both.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
The coder builds it.

## Evidence

## Harvest
