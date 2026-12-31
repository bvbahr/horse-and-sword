---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - Shadows on the ground have no streaks and reach at least 95 m in gritty_lowfi, shown before and after
  - A weak card can do without the added part
  - The card's added time is measured, and is no more than the 0.5 ms of the trial for 5,000 soldiers
  - Shadows do not swim, crawl or pop as the camera creeps or turns, and no seam shows where one map gives way to the next
  - 'Each rule that can break unseen has a test that was seen to fail: the maps'' reach, the snap to whole texels, and that a caster whose shadow falls into a map is drawn into it'
  - The frame limits of D-BL4EQ7G7ZG3F3M3I hold, and the other seven styles gain the same or it is told why not
---

# task/far-shadows

## Purpose
Let soldiers throw shadows as far as the eye follows them, with clean edges, so that a battle looks as if it stands on its ground.

## Scope
In: how far the shadows of the sun and the moon reach, how their edges look, a switch for a weak card
Out: the grass and the glow, which come after; shadows from torches and lamps; the campaign's own renderer

## Context & constraints
- The owner chose the look and its place in the order (D-6MTCAUUJ7V3IRS4A). The trial is to be read, not merged: the picture's code has changed since.
- Bodies are placed nearest first (D-OP7Y5TVY7GKVQYCY) and drawn from a buffer texture, which may spare the near map most casters.
- client/sight.pmr leaves out bodies whose shadow cannot be seen, and was made for the short reach.

### Origin
Promoted from backlog: B-RSSEXPENBJ2NKHO4 Give the battle shadows without streaks that reach further

### Why
The edges of shadows on the ground are streaked, and past some 22 m soldiers throw none. The owner wants this after the five cheap looks and the five speed changes (D-6MTCAUUJ7V3IRS4A).

### Done-when
- Shadows on the ground have no streaks and reach at least 95 m in gritty_lowfi, shown before and after
- A weak card can do without the added part
- The card's added time is measured, and is no more than the 0.5 ms of the trial for 5,000 soldiers

### Notes
The trial is `shadows` in graphics/gfx-look.patch on the shelf: it draws the casters twice, 0.52 ms at 5,000 soldiers and 0.21 ms at 1,000. The speed changes (U-LDNVVJPF4Y7B3LRW) come first: they make a caster 3 to 5 times cheaper to draw.


## Next
Done; it lands with the closing of this task. Three small things are asked of the owner on the shelf, drive-calls/2026-12-31-far-shadows/, and hold nothing up: whatever they choose is new work.

## Evidence
- Reach and streaks: a test holds that a map covers the ground at least 95 m past what the camera looks at; stills before and after, in eight styles, by day, evening and midnight, looked at by the coder, the reviewer and the lead.
- Weak card: `--near-shadows` draws one map. A frame of 5,000 soldiers at 1920x1080, old / three maps / one map: Intel HD 530 49.1 / 53.7 / 48.2 ms, rob1's Radeon 56.4 / 68.5 / 55.3 (from the build before the last change of code; the two agree to 0.06 ms on the Intel chip).
- Added time: 0.36 ms on the RTX 3080 Ti at 3840x2160, four runs a client (0.32 to 0.68), 0.41 in a round at higher load. The processor's part on rob1 went from 6.2 / 7.9 to 6.5 / 8.2 ms, one run a client.
- Standing still: a test creeps and turns the eye and sees the maps come off their whole texels. No seam found in stills. Motion was judged from stills 1/30 s apart, not live.
- Tests seen to fail: fifteen rules broken one at a time by the coder. An independent review broke eighteen, of which the tests saw ten; each guard added for the rest was broken once and seen to fail.
- Frame limits: within on all three scenes at 50128f7e, 2.1, 5.4 and 5.9 ms at the median against 16.67 (bench/results/gate.jsonl).
- Other styles: five gain the same. `ink_banner` gains too, but its hard steps turn a spear's shadow into dots, which is asked of the owner. `baseline` has no shadows and is the same to the pixel.
- Not checked: the owner's laptop with Iris Xe, and how far the shadows of the fallen reach, which nothing in the shipped content shows.
- `mise run check` passed on d69da400, with main merged in, and so did the Windows build of the same code (GitHub run 52980071361).

## Harvest
- [x] decision: three maps of fixed reach, one for a weak card (D-SZWSNGP5GNYKEKV5)
- [x] learning: a late loop of texture reads costs an Intel chip dear (L-WTTW4IKQVTC65CD2)
