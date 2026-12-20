---
date: 2026-12-20
read_if:
  - you keep mutable state in an enum variant behind a pointer
  - a field or local name is refused with a message about a field name
refs:
  - client/follow.pmr
---

# L-NZFF7WQOUPTXV42P Friction (language): pomar does not narrow an enum through a pointer, and own is a keyword

## Observation
In pomar 0.1.2 a match cannot narrow an enum reached through a pointer to change the variant's fields, so the follow camera's changing state had to live apart from its tuning (follow::Chase beside follow::Follow). `own` is a keyword, so it cannot name a variable or a field; the refusal speaks of a field name.

## Why it matters
Both shape how state is laid out and named in pomar code, and the first pushes mutable state out of tagged unions.
