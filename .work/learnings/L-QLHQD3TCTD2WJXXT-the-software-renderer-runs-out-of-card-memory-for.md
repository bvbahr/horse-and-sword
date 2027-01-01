---
date: 2027-01-01
read_if:
  - you test what the client does when the graphics card has no memory left
  - you cap a program's memory to have an allocation fail
refs:
  - client/render.pmr#fit
---

# L-QLHQD3TCTD2WJXXT The software renderer runs out of card memory for real when the client's own memory is capped as it runs

## Observation
llvmpipe keeps what a card would keep in the program's own memory, so `prlimit --as` on a running client, a few hundred MiB above its use, has the next large target refused just as a full card does. Below what is in use it crashes while drawing, before the game asks for anything, and that says nothing of our code. In a test, a size beyond the card's limit is refused by every driver and fills no memory.

## Why it matters
A machine with a large card never shows these paths, and they had been found by reading alone.
