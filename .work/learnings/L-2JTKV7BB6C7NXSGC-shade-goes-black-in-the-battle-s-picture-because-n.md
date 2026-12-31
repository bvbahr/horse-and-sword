---
date: 2026-12-30
read_if:
  - you light, shade or colour something and its dark side comes out black
  - you change the exposure, the filmic curve or the contrast of a style
refs:
  - client/shaders.pmr#grade
---

# L-2JTKV7BB6C7NXSGC Shade goes black in the battle's picture because nothing encodes it for the screen and the contrast turns at half

## Observation
The grade runs the light through a filmic curve and then straight through the contrast, with no sRGB encoding between or after. Values that are linear light are shown as if they were encoded, so what is dim is shown far darker than it is lit. The contrast then turns at 0.5, which pushes everything below that further down.

## Why it matters
More light on a shaded side hardly shows, since the grade takes it away again. Lifting the shade is done where the bodies are lit, by a style's fill, and an encode in the grade would change every style's look at once.
