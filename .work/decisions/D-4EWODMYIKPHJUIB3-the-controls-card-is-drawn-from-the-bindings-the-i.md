---
status: accepted
date: 2026-12-20
read_if:
  - changing the controls, the card, or how the game shows its keys
refs:
  - client/card.pmr
  - content/render/card.json
  - content/render/font.json
---

# D-4EWODMYIKPHJUIB3 The controls card is drawn from the bindings the input reads

## Context
Players need to see the keys in the game, and the keys are content that players and modders rebind.

## Decision
The card shows the bindings the input itself reads, and content says only what each action does.

## Why
A card typed by hand drifts from the keys the moment a binding changes, and a modder who rebinds a key must see the new one; a card that leaves out a bound action is refused at load for the same reason. The letters are a bitmap font of our own in content as a placeholder until the look picks a typeface.

## Consequences
A new action needs its line on the card before the game loads; the card's typeface waits on the art direction.
