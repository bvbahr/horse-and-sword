---
date: 2026-12-19
read_if:
  - you are writing algorithms or multi-result functions in pomar
refs:
  - bench/campaign/main.pmr
  - core/graph.pmr#Placement
---

# L-CLSPHBMBMESCAZSF Friction (library and language): pomar's std has no swap, and the language has no tuples by design

## Observation
Language, by design: there are no tuples (pomarlang doc/spec/structs.md), so in U-YXL6UXBTDOJOZX52 each function returning two things got a named struct (core/graph.pmr#Placement). Library: std has no swap of two places, but `mem::replace` swaps in one line. The hand-written heap in core/graph.pmr is our choice: std/collections/binary_heap.pmr has a BinaryHeap, but no clear or try_push for a heap emptied by forgetting and sized once (L-MHF2K35BZTR73L4Y). Typed JSON decode, in contrast, gave path-bearing errors for free.

## Why it matters
No tuples and small std gaps add boilerplate to hot-path code; the typed decode shows where the library already pays off.
