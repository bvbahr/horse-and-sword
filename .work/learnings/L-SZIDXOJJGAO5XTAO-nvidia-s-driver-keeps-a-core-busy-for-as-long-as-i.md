---
date: 2027-01-01
read_if:
  - you wait for the graphics card with a fence, a query or glFinish
  - you measure what the client's main thread costs while the card is late
refs:
  - client/render.pmr#Wait.for_card
---

# L-SZIDXOJJGAO5XTAO NVIDIA's driver keeps a core busy for as long as it waits for a fence, so a wait asks and sleeps

## Observation
glClientWaitSync with a time limit does not sleep on NVIDIA's Linux driver: it turns on the spot until the fence signals. Asking without a limit and sleeping 0.1 ms between costs no more frame time than the driver's own wait for a timer query, as the frames queued behind keep the card busy while the client wakes.

## Why it matters
The call reads as the patient way to wait, and on the card most players have it takes a whole core from the battle.
