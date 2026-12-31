---
status: accepted
date: 2026-12-31
read_if:
  - you change how shadows are drawn, how far they reach, or what casts one
  - you look for something that a weak graphics card can do without
refs:
  - client/shadow_maps.pmr#Maps
  - client/shadow_reader.pmr
---

# D-SZWSNGP5GNYKEKV5 Three shadow maps of fixed reach lie ahead of the eye, and a weak card draws one

## Context
One map of shadows followed what the camera looked at. Its reach grew with the view, it ended about a quarter of the way beyond what was looked at, and every edge that ran aslant of its texels was streaked. The owner chose the trial's look, with shadows that reach further (D-6MTCAUUJ7V3IRS4A).

## Decision
Three maps lie one about another ahead of the eye, each with a reach that never changes, and each pixel reads the finest that holds it. A body goes into every map that its shadow may be read from, and into no other. A weak card draws one map in their place, by a switch of the client that is off unless asked for.

## Why
A map whose reach follows the view changes the size of its texels, and then every edge crawls. With fixed reaches, and moved by whole texels alone, shadows stand still while the camera creeps and turns.

In a crowd every map is about as full as the next, whatever it reaches, and filling it is most of what it costs. So a fourth map was too dear for what it gave: at 3840x2160 the RTX 3080 Ti took 1.06 ms for all that shadows cost with four, 0.76 with three and 0.34 with the old one. With two, the jump from the fine one to the coarse one was too big.

An old card pays far more: 12 ms of a frame with 5,000 soldiers on rob1's Radeon and 4.6 on its Intel chip, where the one map costs no more than the old one did. A smaller map for the weak card was tried, and the shadows of spears nearly vanished in it.

## Consequences
Whatever new thing casts a shadow has to say which maps it needs, or it throws none. The one map of a weak card changes its reach with the eye's height, so there all shadows change at once, with a margin that keeps them from flickering.
