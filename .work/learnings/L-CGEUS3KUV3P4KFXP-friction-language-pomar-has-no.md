---
date: 2026-12-20
read_if:
  - a compound assignment is refused in pomar
refs:
  - core/battle/melee.pmr
---

# L-CGEUS3KUV3P4KFXP Friction (language): pomar has no |=

## Observation
pomar 0.1.2 has no `|=`: `set a[i] |= x` is refused with "expected = after set target" and a second, unrelated message about lambdas; write `set a[i] = a[i] | x`.

## Why it matters
The second message points away from the cause.
