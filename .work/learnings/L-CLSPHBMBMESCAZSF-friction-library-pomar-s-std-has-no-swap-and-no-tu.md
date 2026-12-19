---
date: 2026-12-19
read_if:
  - you are writing algorithms or multi-result functions in pomar
refs:
  - bench/campaign/main.pmr
---

# L-CLSPHBMBMESCAZSF Friction (library): pomar's std has no swap and no tuples

## Observation
In U-YXL6UXBTDOJOZX52 the missing swap and tuples cost one-field result structs. The hand-written heap in core/graph.pmr is our choice: std/collections/binary_heap.pmr has a BinaryHeap, but no clear or try_push for a heap emptied by forgetting and sized once (L-MHF2K35BZTR73L4Y). Typed JSON decode, in contrast, gave path-bearing errors for free.

## Why it matters
Small std gaps add boilerplate to hot-path code; the typed decode shows where the library already pays off.
