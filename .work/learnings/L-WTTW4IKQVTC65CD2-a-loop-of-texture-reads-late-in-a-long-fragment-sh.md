---
date: 2026-12-31
read_if:
  - you add texture reads or a loop to the shader of the blocks or the ground
  - a frame got slower on an Intel chip and not on others
refs:
  - client/shaders.pmr
---

# L-WTTW4IKQVTC65CD2 A loop of texture reads late in a long fragment shader cost an Intel chip 4 ms a frame, and read first it cost nothing

## Observation
On an Intel HD 530 (Mesa) a new way of reading shadows made every frame 4 ms longer, those without shadows too. The block shader is long, and Intel's compiler has few registers for it: whatever the shader held across the loop over the maps went out to memory and back, 1,178 reads against 490 before. With the shadows read first, before there is anything to hold, it was 432, and the 4 ms were gone.

Timing the shadow pass alone, by leaving it out of every other frame, had not shown it, since both halves ran the slower shader.

## Why it matters
In a long fragment shader the place of a loop with texture reads can cost more than the reads. Time the whole frame against the old build on an Intel chip as well, not only the part that changed; the compiler's own count of spills and fills tells where to look.
