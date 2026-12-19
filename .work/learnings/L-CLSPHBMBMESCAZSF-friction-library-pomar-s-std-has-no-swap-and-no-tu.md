---
date: 2026-12-19
read_if:
  - you are writing algorithms or multi-result functions in pomar
refs:
  - bench/campaign/main.pmr
---

# L-CLSPHBMBMESCAZSF Friction (library): pomar's std has no swap and no tuples

## Observation
In U-YXL6UXBTDOJOZX52 the missing swap and tuples cost a hand-written heap and one-field result structs. Typed JSON decode, in contrast, gave path-bearing errors for free.

## Why it matters
Small std gaps add boilerplate to hot-path code; the typed decode shows where the library already pays off.
