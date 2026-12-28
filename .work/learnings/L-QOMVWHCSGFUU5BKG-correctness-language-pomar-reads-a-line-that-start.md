---
date: 2026-12-19
read_if:
  - you write a long expression or condition in pomar
  - you bump the pomar pin or ask upstream for fixes
refs:
  - docs/m0-evaluation.md
  - toolchain/check-line-starts.sh
---

# L-QOMVWHCSGFUU5BKG Correctness (language): pomar reads a line that starts with - or & as a statement of its own; 0.1.3 refuses all but one kind

## Observation
Language. Up to 0.1.2 a `let total = 10` followed by a line `- 1` passed `pomar check --deny-warnings` and the program printed 10: the `- 1` was a statement of its own whose value was dropped. Only `-` and `&` slipped through, the operators that are also prefix operators (darg-pomar found it in 0.1.0). The owner reported it as https://github.com/bbodi/pomarlang/issues/5, and since 0.1.3 a statement whose value goes nowhere is an error that tells one to put the operator at the end of the line before.

One kind is still silent in 0.1.3 (tried 2026-12-25). In a block used as a value, as in `let d = if c {` over `f(10)` over `- b` over `} else { 0 }`, the call is a statement in its own right and `- b` is the block's value, so d is -b. With a plain name in place of the call it is refused.

## Why it matters
It is the one class of silent wrong code the language itself causes that M0 knew of. Long expressions break after the operator, never before it. Our line-start check in `check:static` stays for the kind the compiler lets through; it can go once that is refused too.
