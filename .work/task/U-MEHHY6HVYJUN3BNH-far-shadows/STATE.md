---
phase: execute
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
A coder builds it on branch far-shadows; then an independent review, the measurements, landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
