---
date: 2026-12-31
read_if:
  - you write or change a test that opens the renderer
  - a drawing test comes near its time limit
refs:
  - client/render_linux_test.pmr#Stand
---

# L-XCLXZZMEDDJ4JBTE A test that draws spends its time compiling shaders, and has to choose its driver in its own environment

## Observation
On Mesa's software driver a test that draws a few small frames spends nearly all its time compiling shaders: 5.5 s with an empty cache, and 3.0 s with GALLIVM_PERF=nopt, which leaves out half of that work. It compiles a program again for each depth test that the program is drawn with, so a test that changes only gl_DepthFunc pays for it too. The size of the frames and of the shadow map does not show. A real card's driver ignores the setting and may take far longer: 19 s on deb19's Intel chip.

SDL_VIDEO_DRIVER in the environment beats a plain SDL hint, so a test that only gives the hint opens a window on somebody's display. Set inside the test before the first call to SDL, the environment is safe: each test is a process of its own. LIBGL_ALWAYS_SOFTWARE=1 is no way to the software driver, since with SDL's offscreen driver it crashes on a host that has a card.

## Why it matters
GitHub gives a client test 10 s, and one more shader costs more than any number of frames. Checks that need the renderer belong together in few tests, and pixels are cheap to look at once it is open.
