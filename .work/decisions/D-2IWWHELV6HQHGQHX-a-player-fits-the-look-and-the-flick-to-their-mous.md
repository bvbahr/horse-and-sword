---
status: accepted
date: 2026-12-24
read_if:
  - you add a player option that scales a value of the content
  - you change the look speed, the flick's distance or their sliders
refs:
  - client/controls.pmr#fitted
  - client/ui/options.pmr#Share
---

# D-2IWWHELV6HQHGQHX A player fits the look and the flick to their mouse by a share of the content's value, on a slider of even ratios

## Context
Mice count from a few hundred to many thousands of steps for the same movement of the hand, so what the owner judged right with one is wrong with another, and by a ratio.

## Decision
What a player sets of the look speed and the flick is a share of the content's value, on a slider whose middle is that value and whose steps are of one ratio. What a player never set is kept as the content has it.

## Why
A share lets a change of the content still reach a player who has set theirs. Steps of one ratio feel alike wherever on the slider they are, where even steps are coarse at the slow end and too fine to notice at the fast one.

## Consequences
A kept share beyond what the content now allows is held at its bound for the run, and the file keeps what the player set.
