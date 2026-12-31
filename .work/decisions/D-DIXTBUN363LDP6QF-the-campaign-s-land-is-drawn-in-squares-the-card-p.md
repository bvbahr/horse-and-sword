---
status: accepted
importance: structural
date: 2026-12-31
read_if:
  - you change how the campaign's map is drawn, or what a frame of it costs
  - you change the block shader that battle and campaign share
refs:
  - campaign_client/squares.pmr#Squares
  - campaign_client/block_order.pmr#surfaces_of
  - client/shaders.pmr
---

# D-DIXTBUN363LDP6QF The campaign's land is drawn in squares the card paints once, and its blocks by small programs out of the battle's text

## Context
One mesh, one picture of the roads and one batch of blocks for the whole land could not show the big map at all, and took 46 ms a frame for the small one on the Intel HD 630, where 16.67 are allowed at 1920x1080.

## Decision
The campaign's land is drawn in squares, finer the nearer they are, and the card paints the picture of each square once. Blocks are placed and drawn only where they are seen. The battle's block shader stays one text, out of which the campaign makes a program for each family of surfaces, with its noise from a picture.

## Why
Each square costs the same whatever the size of the world. The card paints one in a few tenths of a millisecond where the processor would take some milliseconds and a thread. The one large program is run by the Intel card at its narrowest and out of registers; the small ones take little over a quarter of its time. Noise from a picture puts cracks and moss elsewhere than the battle has them, which the owner accepted on 2026-12-31 with about as many cracks as before (sheet drive-calls/campaign-block-pattern on the shelf).

## Consequences
What the shared shader text gains for the battle must keep the campaign's switches working; the smoke run compares the small programs with the whole one. A wall in the campaign does not have its cracks where the same wall has them in a battle.
