---
date: 2026-12-19
read_if:
  - you write pomar loops that fill collections, or boolean expressions over comparisons
  - you pass a mutable pointer local on to another function
refs:
  - core/net/snapshot.pmr
---

# L-KHJS5GEKJI53MEUC Friction (language): operand parenthesising, mut warnings and mut pointer passing cost compile rounds in the net code

## Observation
Writing the net modules in pomar, three rules each cost many compile rounds: an operand of `and`/`or` that compares arithmetic or a range must be parenthesised (a comparison of plain values need not be) and a continuation line may not start with `and`; the failing "stays mut" warning pushes collection-filling loops into a block expression or a per-section helper; and passing a pointer local on needs `mut x` or `&mut x` depending on how the binding was made. The compiler caught every one and its message named the fix.

## Why it matters
The language teaches itself, so none of it blocks, but the rounds add up in a module of several hundred lines, and the warning rule shapes how loops are written. Budget for it in estimates of new pomar code.
