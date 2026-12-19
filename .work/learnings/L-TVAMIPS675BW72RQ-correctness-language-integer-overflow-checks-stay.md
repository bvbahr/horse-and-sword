---
date: 2026-12-19
read_if:
  - you are writing arithmetic that must not crash on bad input
refs:
  - core/cel/vm.pmr
---

# L-TVAMIPS675BW72RQ Correctness (language): integer overflow checks stay on in release, so the evaluator needs explicit wrapping ops

## Observation
Pomar keeps integer overflow checks in release (a `--release` build panics on overflow; tried with 0.1.2), so U-YXL6UXBTDOJOZX52's evaluator uses explicit wrapping ops and its own error value to keep a bad rule from crashing the tick. std has `wrapping_add`, `wrapping_sub` and `wrapping_mul` but no checked operation that reports an overflow, so the evaluator detects it with sign tests for add and subtract and a division test for multiply (core/cel/vm.pmr#add_overflows and its two siblings).

## Why it matters
Mod-supplied arithmetic must never reach a trapping operation. CEL makes an overflow an error value, so an evaluator in any language must detect it; Rust would need its checked operations here too, and only saves the three tests (library, small). What pomar adds is that a forgotten check crashes the tick loudly where Rust's release build would wrap silently.
