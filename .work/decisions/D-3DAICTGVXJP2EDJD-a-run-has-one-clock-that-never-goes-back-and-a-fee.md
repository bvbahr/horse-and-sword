---
status: accepted
importance: structural
date: 2026-12-30
read_if:
  - you draw anything that moves on from the frame before, or read a time in client/stage.pmr
  - you add a battle feed, or a way for a battle or a scene to start again
refs:
  - client/stage.pmr#Now
  - client/stage.pmr#Bodies
---

# D-3DAICTGVXJP2EDJD A run has one clock that never goes back, and a feed says when its battle starts over

## Context
A watched run plays its scene over and over, while a battle fought in it goes on. The bodies, the blood and the light went by one clock that wrapped with the scene, so at each wrap a live battle's bodies forgot their forms and glides, and with body reactions everyone who was ever hit would flinch again. A clock going back also served as the sign that something starts over.

## Decision
A run has one clock that never goes back, and whatever is drawn as going on from the frame before goes by it. What the scene's file lays out in time (the camera's path, the script, the staged army) goes by the scene's own time, which wraps. That a battle or a staged scene starts over is said by its feed; no clock tells it, and the run's clock does not start again even then: what was kept of the bodies and their blood is forgotten instead.

## Why
Two different things, a scene that loops and a battle that starts over, looked alike on one clock, and each reader guessed which it was. A flag from the one who knows leaves nothing to guess, and state that has to be forgotten is forgotten in one place.

## Consequences
A new reader of time in the client picks one of the two clocks on purpose. State that used to be put right by the clock going back is not any more: it belongs with what is forgotten at a start. A replay idles in another phase than the first showing.
