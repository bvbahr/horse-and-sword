---
date: 2026-12-31
read_if:
  - you add a program, or a variant of one, that the client makes at its start
  - a start got slower though the shader cache is full
refs:
  - client/shaders.pmr#whole
  - client/render.pmr#Renderer
---

# L-EVLKQOXK6O47PBFR Intel's driver optimises every program again at each start, also one that it has in its cache

## Observation
On an Intel HD 630 (Mesa 25.0.7, iris) a program whose shaders all come from the driver's cache still takes 5 to 60 ms to make, at every start. A profile shows the driver's optimising passes, not the compiler's: they go over each program again when it is made, and what they take depends on all that the shader's text can reach, also on what its blocks never do. The campaign paints blocks with twenty programs, one for each family of surfaces with and without lamps. When their shared vertex shader brought the wind along for all of them, its start went from 1,350 to 1,625 ms with a full cache; with the wind left out by `#define` where no surface of the family moves, a plaster program went from 20 to 5 ms and the start back to 1,350. Which way the shader returned, how it read its block and how it picked a corner made no difference.

## Why it matters
A full cache does not make many programs cheap. A test on llvmpipe or on a card with a large driver of its own does not show it, and neither does the first frame: the time lies in linking, before anything is drawn. What a program never does has to go before the driver sees it, by a constant or a `#define`; a test at run time costs its share at each start.
