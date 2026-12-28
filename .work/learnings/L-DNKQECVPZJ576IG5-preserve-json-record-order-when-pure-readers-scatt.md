---
date: 2026-12-28
read_if:
  - splitting a pure content reader out of client/ while keeping a client validation layer
refs:
  - core/shapes/units.pmr#Units
  - client/units.pmr#load
---

# L-DNKQECVPZJ576IG5 Preserve JSON record order when pure readers scatter into canonical order

## Observation
A pure schema reader that reindexes JSON array records into canonical roster order loses the original JSON array index unless it retains a mapping back to source record order.

## Why it matters
When a thin client layer runs extra validation after the pure reader succeeds, reporting canonical table indices in `reader::Invalid.section` breaks error diagnostics against out-of-order mod files and fails exact section-index tests. Retaining the source record order keeps client diagnostics aligned with the JSON file; this stops mattering only if post-load client validation is eliminated.
