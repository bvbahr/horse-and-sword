---
date: 2026-12-31
read_if:
  - you change the order of the render passes, or the depth something is drawn at
  - you want to know what a frame draws in vain
refs:
  - client/render_linux_test.pmr#samples_written
---

# L-P6QIGUPLTMG2LEIO A count of the samples a frame writes shows what is painted over, and tests the order of the passes

## Observation
A query of the kind GL_SAMPLES_PASSED around a whole frame counts every sample that is written. When each pass writes only what no later pass covers, the count is exactly the scene's width by its height; whatever is painted over adds to it. With the sky drawn before the field, or at a depth of 0.9999, or under GL_LESS, the count was off by thousands of samples, though the picture showed nothing or a line at the horizon.

The blocks of such a test have to be drawn nearest first, since one that a later block hides is written twice as well.

## Why it matters
The order of the passes and the depth of the sky cost time and leave no trace in a still, so a comparison of pictures cannot guard them. The count can, on any driver, the software one included.
