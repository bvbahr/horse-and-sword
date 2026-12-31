---
date: 2026-12-26
read_if:
  - you hand a soldier's state, or any struct as large, on for every soldier in every frame
  - you measure a saving of less than a millisecond in a frame
refs:
  - client/served.pmr#place
---

# L-TPOO3MB7AGAEEG2A A soldier's state handed on by value costs as much as reading it from the history again

## Observation
Reading a soldier's two states once a frame instead of twice saved nothing at 5,000 soldiers while they were handed on by value, and about 0.2 ms when handed on by pointer. Finding the place of a tick in the history costs nothing that can be measured.

## Why it matters
The cost of a state is in copying its fields, not in looking it up, so a change that saves a read and adds a copy gains nothing. Whole runs in separate processes swing by 0.7 ms on a busy host and cannot show such a gain; old and new taken in turn inside one process can.

The same holds one level down. Copying the description of a body's part for each block it is drawn with was 12 % of the posing on rob1 and 34 % on deb19, and reading it where it lies changed no pixel (graphics-cost/gfx-cost.patch on the shelf).
