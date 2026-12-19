---
date: 2026-12-19
read_if:
  - you are writing arithmetic that must not crash on bad input
refs:
  - core/cel/vm.pmr
---

# L-TVAMIPS675BW72RQ Correctness (language): integer overflow checks stay on in release, so the evaluator needs explicit wrapping ops

## Observation
Pomar keeps integer overflow checks in release, so U-YXL6UXBTDOJOZX52's evaluator uses explicit wrapping ops and its own error value to keep a bad rule from crashing the tick.

## Why it matters
Mod-supplied arithmetic must never reach a trapping operation; the language's safety is a cost in evaluator code, and a benefit elsewhere.
