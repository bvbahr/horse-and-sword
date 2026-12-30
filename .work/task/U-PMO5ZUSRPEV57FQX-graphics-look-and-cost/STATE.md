---
phase: execute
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
Wait for the frame-cost report (branch gfx-cost) and check its figures; the looks are in, checked, and picked by the owner (D-IAW2EATKRWUNNWPJ; built in U-6IGK7TKXZMWI73SH). Then a dert sheet for the ways to cut a frame's time, which also asks about the glow at dusk, the one look left open.

## Evidence
- Looks: nine prototypes on branch gfx-look (07d56aac), worn with `--looks`, off by default. The lead looked through all twelve before-and-after pairs, and measured the card again on gpc21 with the card idle, 5,000 soldiers, both orders: the five cheap looks (noise, horizon, light, foliage, ground) +0.138 and -0.134 ms, where the worker had 0.13; all nine +0.77 and -0.62 ms, where the worker had 0.95 to 1.19 while others used the card.
- The grass shimmers under a slow camera and hides lying blood; ambient shading shows no difference to the eye. The ground's relief shows square texels close to the eye.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: shade goes black in the battle's picture because no sRGB encode follows the filmic curve and the contrast then pivots at 0.5 (client/shaders.pmr, the post pass)
- [ ] learning: a paired bench of two renderers must share their buffers: two identical renderers with buffers of their own differed by 0.3 ms
- [ ] backlog: `hash21` in two of the shaders repeats every 10 cells (127.1 and 311.7 times a whole number), so the grain and the ground's noise tile; mending it moves the green and brown areas (owner's call, on the sheet)
- [ ] backlog: `gritty_lowfi` resolves a G-buffer each frame that it never reads (worker's reading, not yet checked)
- [ ] backlog: draw the sky last, so that what hides it is not painted twice (not measured)
