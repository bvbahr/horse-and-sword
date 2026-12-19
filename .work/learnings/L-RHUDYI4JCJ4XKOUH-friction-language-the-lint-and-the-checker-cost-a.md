---
date: 2026-12-19
read_if:
  - you judge pomar's friction dimension
  - you write a new module in pomar
refs:
  - core/save/bytes.pmr
---

# L-RHUDYI4JCJ4XKOUH Friction (language): the lint and the checker cost a compile round on new modules

## Observation
Language: the lint refuses one-letter parameter names, and the checker refuses mut on an argument that already is a pointer; each cost a compile round when writing a new module. bin's append functions add byte by byte, which costs nothing measurable at 140 KB (the save writes in 0.6 to 3 ms).

## Why it matters
Friction evidence for the evaluation; the byte-wise append is not a reason to write a faster path.
