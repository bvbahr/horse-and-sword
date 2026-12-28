---
status: accepted
date: 2026-12-25
read_if:
  - you change how a soldier goes from fighting to standing, or rest_ms
  - you look for time in posing
refs:
  - client/pose.pmr#mixed
  - content/render/poses.json
---

# D-7CXIU5CGHX7YITYG A fighter comes to rest by a blend of where fight and idling place each block, over one time for every weapon

## Context
A soldier who fights was posed by his fight and one who stands by his idling, and nothing led from one to the other: a weapon whose blow was dropped jumped by 27 cm in the median. Blows are read by how weapons move, so a jump without a blow behind it misleads.

## Decision
On the way to rest a block is placed between where the fight has it and where the idling has it, over one time for every weapon (`rest_ms`), and only so near the eye that a jump would show. A fight begun from full idle ends the idling at once; one begun on the way to rest goes on from there.

The owner took 0.65 s for it on 2026-12-24, and about 5 % more posing time in the crush (8.25 ms against 7.84 on rob1.lan).

## Why
Blending where blocks end up needs no knowledge of either motion, so a new idle or a new blow is covered as it is. A blend into a blow would hide its first 50 to 80 ms, which is what a foe reads; from full idle the start is therefore not blended. The way to rest has no such reader, and an even one reads as a man who gives up his blow.

One time for all weapons keeps the moment when a man looks ready again the same for each. A long way then goes fast: a spear beside a shield comes back up to 1.7 times as fast as it stabs, which the owner saw and accepted.

## Consequences
When posing must become cheaper, this is the first place to look: it is paid by every soldier near the eye who comes to rest.

A blow that follows another within 0.65 s is harder to see coming for about a tenth of a second than one begun from rest; a feint is that case.
