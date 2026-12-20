---
date: 2026-12-20
read_if:
  - you write a block that passes a *mut parameter on
refs:
  - core/save/battle.pmr
---

# L-O7KSLIXO62CZNDG4 Friction (language): a block taking a mut pointer must name it mut

## Observation
A block taking a `*mut` parameter must be written `{ mut w => f(mut w) }`; `{ w => f(w) }` fails as read-only.

## Why it matters
The error names the call, not the block's parameter, so the cause is easy to miss.
