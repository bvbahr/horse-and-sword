---
date: 2026-12-20
read_if:
  - you build a struct from another with a few fields changed in pomar
refs:
  - core/battle/content.pmr
---

# L-GXBBB35Y7J6DGTFX Friction (language): pomar has no struct update syntax

## Observation
pomar 0.1.2 has no `..base` struct update: a struct with a few fields changed is built from locals, field by field.

## Why it matters
Structs with many fields (content records, render settings) need a helper or a full constructor where other languages would copy and override.
