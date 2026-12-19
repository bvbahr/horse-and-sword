---
date: 2026-12-19
read_if:
  - you write a long expression or condition in pomar
  - you bump the pomar pin or ask upstream for fixes
refs:
  - docs/m0-evaluation.md
---

# L-QOMVWHCSGFUU5BKG Correctness (language): in pomar 0.1.2 a line that starts with a binary operator still silently starts a new statement, under --deny-warnings

## Observation
Language. darg-pomar found it in 0.1.0 (darg-pomar:.work/learnings/L-L4QOBY5Y7ZUK4JIV-in-pomar-a-line-that-starts-with-a-binary-operator.md), and it holds in 0.1.2: a `let total = 10` followed by a line `- 1` passes `pomar check --deny-warnings` and the program prints 10. The `- 1` is a statement of its own whose value is dropped without a warning. A continuation that starts with `and` is refused (L-KHJS5GEKJI53MEUC), but one that starts with an arithmetic operator is not. Nothing in `mise run check` catches it; a search of the repo's `.pmr` files at M0's end found no line that starts with `+`, `-`, `*`, `/` or `%` and a space.

## Why it matters
It is the one class of silent wrong code the language itself causes that M0 knows of, and Rust has no equivalent. Long expressions break after the operator, never before it; a warning upstream would close it and is the first fix worth asking for.
