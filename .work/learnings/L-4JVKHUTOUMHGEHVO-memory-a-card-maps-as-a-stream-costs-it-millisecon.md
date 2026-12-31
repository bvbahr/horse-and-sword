---
date: 2026-12-30
read_if:
  - you change how the blocks of the bodies reach the graphics card
  - several threads are to write straight into a buffer of the card
refs:
  - client/block_store.pmr#Store
---

# L-4JVKHUTOUMHGEHVO Memory a card maps as a stream costs it milliseconds for each block it reads there, and the same mapping as static memory costs nothing

## Observation
Threads wrote the blocks straight into a mapped buffer, the way the documentation leads to: storage given as GL_STREAM_DRAW, then an unsynchronised map. With 145,000 blocks on the RTX 3080 Ti the card then took 4.1 ms a frame instead of 1.1, even at higher clocks, since it read each block from the host's memory. Named GL_STATIC_DRAW and otherwise the same, it cost nothing. rob1's two weak chips showed no difference, as both share or copy the memory anyway.

## Why it matters
The usage word is no mere hint there: it decides where the memory lies. The processor's time looks better with either, so only the card's own time shows the mistake, and only on a card with memory of its own.
