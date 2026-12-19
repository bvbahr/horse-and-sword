---
date: 2026-12-19
read_if:
  - you author or change a scripted camera path
refs:
  - client/camera_path.pmr
---

# L-2PRYT3LOLVGLOTUM Correctness (our design): a Catmull-Rom camera path overshoots between unevenly spaced keys and went under the ground

## Observation
Our design. A first path built on Catmull-Rom splines overshot between unevenly spaced keys and dipped below the ground; sampling the path offline found it, not the bench.

## Why it matters
A bench path defines the worst case; sample it offline before trusting its numbers.
