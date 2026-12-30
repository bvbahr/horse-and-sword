---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - The owner has a dert sheet that ranks the options for the look, each with a before-and-after picture from the running client and its measured cost
  - The sheet says where a frame's time goes today on the processor and the card, and what each way of cutting it gives, measured or marked as an estimate
  - What the owner picks stands in the backlog, and the spikes' branches are kept or deleted as the owner says
---

# task/graphics-look-and-cost

## Purpose
Find what would most improve the battle's picture and what would most cut its cost, inside the chosen gritty_lowfi direction, and show it so that the owner can pick what gets built.

## Scope
In: prototypes of single looks on the battle's picture, and of ways to cut a frame's time, on spike branches, each measured
Out: landing any of them; another art direction than gritty_lowfi; creatures, which went to fantastic-battle (D-ZW4UHEFQ37SNLZU4)

## Context & constraints
- The look is the owner's call; nothing of the spikes merges before the pick, and a pick is built anew to the project's rules, not merged from the spike.
- The card is measured on gpc21, the processor on rob1 under its lock (L-LMYAORUVHO3EOSPP). The weakest target, an Iris Xe laptop, can only be estimated here.


## Next
The owner has answered both sheets; close.

## Evidence
- Looks: nine prototypes on branch gfx-look (07d56aac), worn with `--looks`, off by default. The lead looked through all twelve before-and-after pairs, and measured the card again on gpc21 with the card idle, 5,000 soldiers, both orders: the five cheap looks (noise, horizon, light, foliage, ground) +0.138 and -0.134 ms, where the worker had 0.13; all nine +0.77 and -0.62 ms, where the worker had 0.95 to 1.19 while others used the card.
- Where a frame's time goes, and ways to cut it: branch gfx-cost (ad2eb927), prototypes behind environment variables. The lead worked the main figures out again from the raw rows, with the same result. A crush of 5,000 at 1920x1080, p50 / p99 in ms, main to all five changes: RTX 3080 Ti 3.4 / 7.7 to 1.6 / 3.0, Radeon of rob1 86 / 176 to 42 / 104, Intel HD 530 of rob1 about 79 / 230 to 35 / 109; rob1's processor 8.8 / 13.9 to 4.9 / 7.0 with four threads. The frame limits are met without them.
- The owner's picks (sheet graphics-cost, 2026-12-30): all five speed changes before shadows and grass, the glow, delete the trial branches. They stand in D-6MTCAUUJ7V3IRS4A, U-LDNVVJPF4Y7B3LRW, B-RSSEXPENBJ2NKHO4, B-FHHE2WEZWOELOG7N and B-6653HIGIJ5GRWIXI. Each branch lies on the shelf as a patch that gives its tree back (gfx-cost.patch, gfx-look.patch).
- The picture stays: threads and no outline target change no pixel, all five together at most 0.038 % of the pixels of a still.
- Not covered: Windows and macOS, an Iris Xe, tests of the threads, `mise run check` of the prototype.
- The grass shimmers under a slow camera and hides lying blood; ambient shading shows no difference to the eye. The ground's relief shows square texels close to the eye.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: shade goes black in the battle's picture because no sRGB encode follows the filmic curve and the contrast then pivots at 0.5 (client/shaders.pmr, the post pass) → L-2JTKV7BB6C7NXSGC
- [x] learning: a paired bench of two renderers must share their buffers: two identical renderers with buffers of their own differed by 0.3 ms → L-PUYFYANPURGO4E47
- [x] dropped, mended by the noise of U-6IGK7TKXZMWI73SH: `hash21` in two of the shaders repeats every 10 cells (127.1 and 311.7 times a whole number), so the grain and the ground's noise tile; mending it moves the green and brown areas (owner's call, on the sheet)
- [x] backlog: the five changes that make a frame faster → U-LDNVVJPF4Y7B3LRW: bodies posed on several threads; nearest men first; blocks from a buffer texture, three faces each; no outline target for a style without ink (the post pass returns before it reads it when style_mode is 0); the sky last, at exactly the far plane
- [x] learning: a buffer mapped with GL_STREAM_DRAW cost the RTX 3080 Ti 3 ms at 145,000 blocks, and GL_STATIC_DRAW with the same mapping cost nothing (client/render.pmr, the upload) → L-4JVKHUTOUMHGEHVO
- [x] learning: `render_gate` keeps the camera far from the men and hides the card's worst case; judge what the card pays on `render_gate_crush`, where the men's surfaces are most of a weak card's frame → L-OS6TUBTUWLVXXMLE
- [x] learning: compare ways of drawing within one frame, since a card changes its clocks between runs; SDL_HINT_EGL_DEVICE=1 picks rob1's Intel chip → L-PUYFYANPURGO4E47 and L-IQDG4DGGZLUJTBTG
- [x] learning: a `Part` copied by value for each block was 12 % of the posing on rob1 and 34 % on deb19 (client/pose.pmr) → L-TPOO3MB7AGAEEG2A
- [x] backlog → B-QK2QSKFZ2LS5FMKJ: a block shader for each family of surfaces, lamps listed per block, noise from a picture and compared shadow taps: the campaign measured 19 to a little over 5 ms for a million shaded pixels on deb19's Intel HD 630, on houses and trees (campaign-spike/evidence/p3-blocks-probe-deb19.log on the shelf). The same log has the blocks at 130 to 32 ms over roofs, and 44 to 14 near a town, by drawing their depth first in a small program of its own; the families save 21 to 25 % after that, and two of them nearly all that six do. For soldiers our own split alone gave 14.7 to 13.1 ms on rob1's HD 530 and nothing on the other cards (gfx-cost, 385b3049), so measure the rest on soldiers before building it
