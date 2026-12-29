---
date: 2026-12-19
read_if:
  - you write a long expression or condition in pomar
  - you bump the pomar pin or ask upstream for fixes
refs:
  - docs/m0-evaluation.md
  - toolchain/check-line-starts.sh
---

# L-QOMVWHCSGFUU5BKG Correctness (language): a line that starts with - or & is a statement of its own to pomar, which since 0.2.0 refuses it wherever it drops a value

## Observation
Language. Up to 0.1.2 a `let total = 10` followed by a line `- 1` passed `pomar check --deny-warnings` and the program printed 10: the `- 1` was a statement of its own whose value was dropped. Only `-` and `&` slipped through, the operators that are also prefix operators (darg-pomar found it in 0.1.0). The owner reported it as https://github.com/bbodi/pomarlang/issues/5. 0.1.3 refused a statement without effect, and 0.2.0 refuses every dropped result, a call's too, so `f(10)` over `- b` at the end of a block used as a value is an error as well.

What 0.2.0 still takes (tried 2026-12-29) is `- b` after a `set y = f(10)` or a `let _ = f(10)` at the end of such a block, where the block's value is -b. Nobody gets there by splitting a line that was right: joined up, the block has no value and does not compile.

## Why it matters
It was the one class of silent wrong code the language itself causes that M0 knew of, and the compiler now closes it. Long expressions still break after the operator, since the other way is an error.
