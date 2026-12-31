---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - The battle in gritty_lowfi shows the five looks by itself, with their values in content and no trial flag, and before-and-after pictures from the client stand on the shelf
  - A paired bench on the card shows at most 0.2 ms more for 5,000 soldiers at 1920x1080
  - Night, dusk and the other styles were looked at and none is worse to read
---

# task/five-cheap-looks

## Purpose
Give the battle the five looks of the trial that cost next to nothing: noise without a grid, a horizon in haze, shaded sides that can be read, calmer trees, and ground with relief.

## Scope
In: the looks noise, horizon, light, foliage and ground of the trial (graphics/gfx-look.patch on the shelf), built to the project's rules
Out: shadows (B-RSSEXPENBJ2NKHO4), grass (B-FHHE2WEZWOELOG7N), glow, ambient shading; the trial's `--looks` flag

## Context & constraints
- D-6MTCAUUJ7V3IRS4A says why these five; D-ZH3RZGOSY5JDPI3L keeps the art direction, D-QWB453AEFXYCXAID the times of day and readable nights, D-IXVTAKKSGLMVXCRF values in content.
- The trial showed: a cheaper haze by skipping ridges that the ground hides; relief that shimmers a little at a slant and shows square texels close to the eye.
- Pictures of the trial: folder graphics on the shelf.


## Next
Close: on main as 58ea0f0b.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The five looks show in gritty_lowfi by themselves, with their values in content (the style files, atmosphere.json, sides.json) and no trial flag: branch cheap-looks, 7fa89cc8 to 17414166. 21 pairs of pictures, two faults mended and two films stand on the shelf in cheap-looks/.
- Cost on gpc21's RTX, gfx_bench_5k at 1920x1080, old and new client in turn: 1.955 to 2.063 ms at p50, so 0.11 ms more where 0.2 was allowed.
- The lead looked through the pairs of dawn, evening, dusk, midnight and all eight styles: none is worse to read. Men and horses are lighter in the dark, by 3.3 levels of 255 at dusk and 1.2 at midnight, since a style's fill is one value for all hours.
- In motion the ground is about as steady as before: with the camera's movement taken out, 1.54 levels from frame to frame against 1.50 at 2 to 4 m in a walk, 1.74 against 1.53 at 4 to 8 m in a gallop, and less than before further out.

- Two reviews, the second of the looks' last commit (a92e5fe7), and a third of the test changes, all with "it may be merged"; a full `mise run check` passed on 1367fae0, and the branch is on main as 58ea0f0b.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [x] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a ground pattern has to fade by how much ground a pixel covers, not by distance alone, or it shimmers from above and when galloping
- [x] learning: the edge of anything drawn as squares far off has to be blended over a pixel, or it jumps whole pixels in a slow turn
