---
status: accepted
date: 2027-01-01
read_if:
  - you add a way to start the game, or a flag that plays
  - you change where a battle or a wait ends to
refs:
  - client/front.pmr#frame
  - client/scenario.pmr#Opening
  - client/main.pmr#Rounds
---

# D-S5LQUYPVUUYOOOAD The game opens at a screen only when nothing stands after its name, and such a run comes back to it

## Context
A friend who started the game got a battle of their own, and needed a terminal to join another's. The owner wanted a screen for it, and "keep it super simple" (drive-calls/2026-12-26h-with-friends, how-to-join).

## Decision
A run with nothing after the program's name opens at the screen to play alone, join or host, and whatever ends its battle or its wait, but the closed window, leads back there with the reason. A run with any flag goes past the screen and never comes to it.

## Why
- Whoever writes a flag has chosen already, and a script would hang on a screen.
- Everything is loaded before the screen shows, so a press begins at once and the wait for the shaders stays in one place.
- The reason that stands there is the last one the program had, by one rule for every way out, so nobody has to remember what flashed by.

## Consequences
- One process plays many battles. What a round makes must go with the round, and what is made once must be told apart from it.
- A played run with flags keeps its old ends, so each end has two cases to test.
