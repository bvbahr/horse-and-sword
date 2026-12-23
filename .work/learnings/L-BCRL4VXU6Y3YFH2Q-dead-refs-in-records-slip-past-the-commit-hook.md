---
date: 2026-12-23
read_if:
  - you move or rename a function or file that records point at
refs:
  - .githooks/pre-commit
---

# L-BCRL4VXU6Y3YFH2Q Dead refs in records slip past the commit hook

## Observation
A stale ref in a record passes two nets. A ref `path#read_units` still resolves when the function has become `Type.read_units`, so a moved function does not show. And the commit hook's `dp check` prints a broken ref but lets the commit through, so it is the next full `mise run check` that fails.

## Why it matters
After moving or renaming code that records point at, search the records for its old name rather than trust a quiet hook.
