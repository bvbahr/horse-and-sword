---
created: 2026-12-22
---

# B-2JF26CIGN3W2X5MX A bench option that shows a pass in every other frame and prints the two halves

## Why
Whole runs cannot resolve a GPU cost under about 0.3 ms on gpc21; alternating frames within one run can. The blood measurement used a scaffolded build for it, which is gone.

## Done-when
- one flag of the client's bench alternates a named pass and prints the GPU time of both halves

## Notes
TODO
