---
status: accepted
date: 2026-12-25
read_if:
  - you change what size the interface starts at, or when the options file names one
  - you give a bench or a picture run another window size
refs:
  - client/ui/options.pmr#start_size
  - client/choices.pmr
---

# D-E43ITKXDJEPB4LEE A player who has picked no interface size starts at the one for their window, and only a played run does so

## Context
TODO: the forces and constraints that made a decision necessary.

## Decision
TODO: one or two sentences of intent. Point at the code through `refs`; do not describe it.

## Why
A new player on a 4K screen should be able to read the game before they find the options. So a player who has picked no size starts at the one that makes the interface as large as on the display its layouts were drawn for (the owner, 2026-12-24).

Only a played run does so. Benches and pictures keep 100 %, whatever window they are given, or their numbers and pictures would change meaning with the machine they run on.

The size a player picks is written and kept, also when it is the one they started at: after that the window no longer decides. There is no way back but to delete the options file; nobody has asked for one.

## Consequences
TODO: what this makes easier, harder, or forbidden from now on.
