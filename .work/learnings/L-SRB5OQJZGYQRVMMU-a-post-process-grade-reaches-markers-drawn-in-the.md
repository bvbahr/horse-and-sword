---
date: 2026-12-20
read_if:
  - drawing markers, UI or anything in the scene that must keep its content colour; changing the post pass, MSAA or the scene targets
refs:
  - client/shaders.pmr
  - client/render.pmr
---

# L-SRB5OQJZGYQRVMMU A post-process grade reaches markers drawn in the world unless their coverage tags them

## Observation
Correctness, our design. The art merge's grade runs over every scene pixel, so markers drawn unlit and unfogged still came out washed (the guard blue about as light as the grey sky). Tagging them with a part id tested for equality failed at every edge under 4x MSAA, because the resolve averages float samples (as OpenGL specifies), leaving a graded ring that swallowed thin and far markers. A coverage value in an otherwise unused channel resolves linearly and blends graded and content colour by the share the marker covers.

## Why it matters
Any new pass that must survive the grade (text in the world, selection marks) needs the same coverage, and any id read after a resolve is only valid away from edges.
