---
date: 2026-12-31
read_if:
  - you draw depths first with one shader program and paint with another
  - you leave parts out of a vertex shader by a switch
refs:
  - client/shaders.pmr#WIND
  - campaign_client/block_render.pmr#Blocks
---

# L-GPSZINQJOA3XRLNI Intel's compiler puts a corner elsewhere once a vertex shader is cut down, whatever invariant says

## Observation
A pass that draws depths first and a program that paints with LEQUAL or EQUAL must put every corner in the same place to the last bit. `invariant gl_Position` promises that only as long as the compiler sees the same arithmetic in both. On the Intel HD 630 (Mesa 25.0.7) a vertex shader that had lost some branches for surfaces it never draws, with every formula that remained untouched, came to another place for 48 of 9.4 million corners of the flames; on llvmpipe there was no difference, so tests without that card do not find it. Saying a sign as a value instead of by an `if` did not help either.

## Why it matters
Safe is to leave out a part whole, before it touches the result (here the wind, for programs in which nothing moves), and to leave the text alone wherever some of it stays. How it was found: transform feedback of `gl_Position` from both programs over random blocks, on the card itself.
