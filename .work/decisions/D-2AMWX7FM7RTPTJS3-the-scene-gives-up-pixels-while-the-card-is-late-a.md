---
status: accepted
date: 2026-12-26
read_if:
  - you spare the graphics card, or change what a played frame draws by how long it takes
  - you change when the scene's size goes up or down
refs:
  - client/scene_size.pmr#Rule
  - client/scene_size.pmr#grow
  - content/render/render.json
---

# D-2AMWX7FM7RTPTJS3 The scene gives up pixels while the card is late, and tries for more ever more rarely

## Context
A played window fills the display, and a 4K one asks four times the pixels of the card. The card's time is all that tells whether it keeps up, and it tells little: one that saves power runs slowly until it is almost busy, so it looks late when it has room and shows no room when it has.

## Decision
A played scene gives up pixels while the card is late, never under a 1920x1080 window's, and the interface keeps the window's own. Room that shows clearly is given back at once. Room that does not show is only tried for, a step at a time, and each try that was too much makes the wait for the next one longer. Benches, pictures and scripted runs draw every pixel.

## Why
A battle that stutters costs a player more than a soft picture, and the owner found the softest one good enough to play. But a card at its limit cannot be told from one that rests except by asking for more, and the player sees each try that fails come and go. So the owner had the tries go on, but more rarely each time (2026-12-25).

Under a load so even that no battle has it, a card may rest at a low clock and hold the softest picture without a try. Asking it anyway was tried and gave late frames for little.

## Consequences
What the card's time means belongs to this rule alone: whoever wants to spare the card in another way goes by the scene's size, not by a second reading of the time. How soon, how far and how rarely are values of content.
