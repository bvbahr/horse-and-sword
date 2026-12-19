---
created: 2026-12-19
---

# B-RJTPSPV4Z2LOEPFY Cheaper idle target search and a sparser grid build for the battle sim

## Why
The battle sim has room under its gate today; when richer behaviour eats it, these are the known cheap wins.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
If a richer sim eats the headroom: skip the target search while no enemy formation is within acquire range plus formation extent; build the grid in parallel or sparsely (32,000 cells zeroed and summed per tick on the gate field). Also: the off-field formation error names `x` even when `y` or `heading` is the cause (core/battle/content.pmr, fits).
