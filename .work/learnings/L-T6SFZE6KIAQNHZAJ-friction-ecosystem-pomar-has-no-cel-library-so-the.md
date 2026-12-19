---
date: 2026-12-19
read_if:
  - you are weighing pomar against a language with a CEL library
refs:
  - core/cel/cel.pmr
---

# L-T6SFZE6KIAQNHZAJ Friction (ecosystem): pomar has no CEL library, so the evaluator was written from scratch

## Observation
U-YXL6UXBTDOJOZX52 found no CEL library for pomar and none with a C ABI, only skelly's TypeScript one; the milestone's later search (U-CU3XTACESHQUN24O, D-LRKL7YDBLC24CA6T) found C++ (cel-cpp, with a Rust wrapper), Go and Rust implementations, each needing a C wrapper of our own to call from pomar. The evaluator (core/cel, without its test) is about 1,100 lines of pomar.

## Why it matters
Evidence for the language evaluation: a missing ecosystem piece cost real code, but a bounded amount.
