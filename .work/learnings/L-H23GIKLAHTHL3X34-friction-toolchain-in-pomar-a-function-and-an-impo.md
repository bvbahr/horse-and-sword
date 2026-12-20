---
date: 2026-12-20
read_if:
  - you import a module whose name a function or field in the importing file already uses
refs:
  - client/served.pmr
---

# L-H23GIKLAHTHL3X34 Friction (toolchain): in pomar a function and an imported module, or a struct field, may not share a name

## Observation
client/served.pmr has a function `melee`; importing the module core/battle/melee there clashed with it, so t-chop-thrust-rules imported the module as `battle_melee` and named the field holding the rules `rules`.

## Why it matters
Renaming a function or a module later can break imports elsewhere with a name clash; an alias on the import is the cheap way out.
