---
phase: finalize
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
Land it once check and Windows run 53111060098 have passed, and close.

## Evidence
- **The battle goes on (d574773e):** a played client on the software renderer, its memory capped 256 MiB above its use, its window taken from 640x360 to 3840x2160: the scene stays 640x360, whole and coarse, and the log says so once. The build before ends there with `TargetFailed` (the shelf's `window/full-card-trial/`).
- **Its own size again:** back at 640x360, and at 3840x2160 with the cap lifted, the log has no new line; the render test asserts both sizes.
- **Vsync (1c88a290):** a refusal is in the log with SDL's reason, in the test and on Xvfb.
- **Without the change** each test fails; 48 of 48 pictures of runs nobody plays are the same to the byte.
- **Review** by GPT 6.3 astra (the shelf's `window/reviews/full-card-r1.md`): nothing above low, 6 low. A false comment is mended, three are noted in B-N2QQWUT4TCM2RR7Z. Left: the three quarters' exact ratio has no test, and the names of deleted targets are deleted twice where nothing can be made, which GL ignores.
- **Checks on 252008a5:** `mise run check`, `check:traps`, `smoke`, `net:hash` and `save:resume` passed.
- **On the merged code:** `mise run check` passed on 638bb4d7; `check:traps` and Windows run 53111060098 on 5d1e39c6, which differs by a comment.

Not tried: a real card out of memory, Windows by hand, the steps of three quarters under a real shortage, a card on which nothing can be made.

## Harvest
- [x] decision: why a settled window's scene may stay smaller (into D-5MU2ALP7WVSC6ZMJ)
- [x] backlog: the low findings (into B-N2QQWUT4TCM2RR7Z)
- [x] learning: how to have a card run out of memory for real (L-QLHQD3TCTD2WJXXT)
