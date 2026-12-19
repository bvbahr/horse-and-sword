---
date: 2026-12-19
read_if:
  - passing blocks as callbacks; frame loops that can fail; own values held across a block
refs:
  - client/main.pmr#show_battle
---

# L-NVI7BF6VVCABPI4V A return inside a #block argument leaves the function the block is written in

## Observation
A frame loop can take its feed as a block and still fail its caller, but the caller may hold no own value across the block; that is why the hosted run is split into show_battle, watch and follow.

## Why it matters
Language semantics to know before designing callback-heavy code.
