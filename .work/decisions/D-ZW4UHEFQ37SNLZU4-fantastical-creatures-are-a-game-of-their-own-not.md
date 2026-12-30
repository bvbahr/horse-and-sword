---
status: accepted
date: 2026-12-30
read_if:
  - you consider creatures, magic or another setting for this game, or bring a change from or to fantastic-battle
refs:
  - PILLARS.md
---

# D-ZW4UHEFQ37SNLZU4 Fantastical creatures are a game of their own, not a mod of this one

## Context
Fantastical creatures were being looked at as a mod of this game: how to model them from rigid blocks and make them fit in.

## Decision
They become a game of their own, fantastic-battle, split from this repo with its history on 2026-12-30, and no creature work goes into this game.

## Why
The owner (2026-12-30): it is too different. This is a mount and blade type of game, where the player is one fighter among their men; the other is commanded from above, like Total War with the feel of Heroes of Might and Magic 3 and 4.

## Consequences
- What only creatures would need of this engine (bodies wider than 0.85 m, blows no guard stops, sweeps, flight) is that game's to build.
- The rule vocabulary still must not assume a mundane world (PILLARS.md), since a third-party mod may want what this game does not.
- A fix both games need is made in one and carried to the other by cherry-pick.
