---
date: 2026-12-31
read_if:
  - you test what happens at a driver's limit for buffer textures
refs:
  - client/block_store.pmr#Store
---

# L-4R6IUYEXZ3WNRHFQ softpipe draws wrongly at its own limit of texels, so it cannot show whether a program keeps to the limit

## Observation
softpipe, Mesa's reference driver, is the one at hand whose texture buffers end at exactly the 65,536 texels that OpenGL promises, so it looks like the place to try a program at that limit. Drawing 16,384 blocks from one texture it leaves things out: the player's mark was missing. With 4,096 blocks to a texture it matches the old client pixel for pixel, and llvmpipe is right at either size.

## Why it matters
A wrong picture there says nothing about the program. The test gives the block store a small number of blocks to a texture on llvmpipe instead. No real card with so low a limit has been tried.
