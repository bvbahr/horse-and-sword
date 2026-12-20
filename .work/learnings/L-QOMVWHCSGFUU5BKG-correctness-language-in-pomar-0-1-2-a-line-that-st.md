---
date: 2026-12-19
read_if:
  - you write a long expression or condition in pomar
  - you bump the pomar pin or ask upstream for fixes
refs:
  - docs/m0-evaluation.md
  - toolchain/check-line-starts.sh
---

# L-QOMVWHCSGFUU5BKG Correctness (language): in pomar 0.1.2 a line that starts with - or & still silently starts a new statement, under --deny-warnings

## Observation
Language. darg-pomar found it in 0.1.0 (darg-pomar:.work/learnings/L-L4QOBY5Y7ZUK4JIV-in-pomar-a-line-that-starts-with-a-binary-operator.md), and it holds in 0.1.2: a `let total = 10` followed by a line `- 1` passes `pomar check --deny-warnings` and the program prints 10. The `- 1` is a statement of its own whose value is dropped without a warning. Only `-` and `&`, the operators that are also prefix operators, slip through: a continuation starting with `+`, `/`, `%`, `^`, `<<`, `==`, `<` or `or` is a compile error, and a leading `*` fails as a dereference unless the operand is a pointer (each tried with 0.1.2). Nothing in `mise run check` catches it. A search of the repo's `.pmr` files at M0's end found no line that starts with `-`, and the only lines that start with `&` are arguments of a call split over lines (core/campaign/rules.pmr), which are not continuations.

## Why it matters
It is the one class of silent wrong code the language itself causes that M0 knows of, and Rust has no equivalent. Long expressions break after the operator, never before it; a warning for a dropped expression value would close it upstream. Here `check:static` closes it: `pomar fmt --check` already rewrites a spaced `- 1` to `-1`, so only an unspaced `-1`, `-x` or `&x` line reaches our line-start check, which refuses it after a line that ends a statement.
