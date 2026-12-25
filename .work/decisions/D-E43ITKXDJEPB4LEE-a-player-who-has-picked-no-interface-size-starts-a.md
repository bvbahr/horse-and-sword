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
On a 4K screen the interface at 100 % is too small to read, and a new player would have to find the options before they could. The owner chose on 2026-12-24 that a large window starts larger by itself. The options file names a size only once the player has picked one (D-T4TFBEYAMAZWVY4N), so the two can be told apart.

## Decision
A played run with no size picked starts at the one that makes the interface as large as on the display its layouts were drawn for, as far as the window holds it. A run nobody plays keeps 100 % on every window.

## Why
- Nobody should have to hunt for a setting to be able to read, least of all at a playtest where players bring screens of their own.
- Benches and pictures must mean the same on every machine, so the window may not change what they draw.
- A size the player picked is theirs, also when it is the one they started at: a later, larger window does not overrule it.

## Consequences
- Whoever touches the slider once keeps that size for good; the way back to the size for the window is to delete the options file.
- A picture of what a player on a large screen sees at the start needs a played run in a real window.
