---
status: accepted
date: 2026-12-25
read_if:
  - you change how the game's window opens, or offer full screen or a choice of display
  - you draw by the size of the window or the scene's targets
refs:
  - client/display.pmr#open
  - client/render.pmr#fit
---

# D-5MU2ALP7WVSC6ZMJ A played window opens maximised with its frame, and the scene is made anew only once its size has settled

## Context
The game opened at 1920x1080 on every screen, and read its window's size once. Players of a playtest bring screens of their own, and a window they resized showed a cut picture.

## Decision
A played run given no size opens an ordinary window with its frame, maximised, and not full screen. Its frame follows the window at once, while the scene's targets are made anew only when the size has held for a moment, the scene stretched until then. A run nobody plays draws the size it is told on any display.

## Why
- A window with its frame can be moved, made smaller and left without knowing a key; full screen takes a player's desktop from them, and is a setting they can be offered later.
- Making a 4K window's targets takes about a frame's time, which every frame of a drag of the window's edge would spend.
- Benches and pictures must mean the same on every machine.

## Consequences
- The binding opens no window with flags, so the played window borrows a hidden one's context until it does.
- Whatever draws by the frame's size must read it each frame, and whatever samples the scene by its targets' own.
- The targets can stay smaller than a window that has settled: a card with no room for them at its size gets fewer pixels, since a coarse picture costs a player less than the battle does.
