---
date: 2026-12-23
read_if:
  - you move or rename a function or file that records point at
refs:
  - .githooks/pre-commit
---

# L-BCRL4VXU6Y3YFH2Q A ref to a function that became a method still resolves

## Observation
A ref `path#read_units` still resolves when the function has become `Type.read_units`, so neither the commit hook nor `mise run check` shows that it moved. A ref to a file or a name that is gone is refused at the commit.

## Why it matters
After moving or renaming code that records point at, search the records for its old name rather than trust a quiet hook.
