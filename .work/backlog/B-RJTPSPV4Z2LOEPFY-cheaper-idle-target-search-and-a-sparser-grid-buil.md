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
- Tried and not kept: the grid marks whose men a cell holds, and walks that look for foes leave out cells of comrades alone (989736b8, with its tests; taken back by d0dffe74). It took 0.15 ms off the crush's tick of 3.03 and put 0.03 on co-op's of 1.21 (deb38.lan, 1 thread). Worth taking up again once the crush nears the gate and co-op does not. What costs most there: room_m has every man look for a foe within 1.4 m (0.9 ms), and look_every_ms has him choose anew ten times a second (0.3 ms); looking five times a second would halve the second, and is the owner's to judge by feel.
