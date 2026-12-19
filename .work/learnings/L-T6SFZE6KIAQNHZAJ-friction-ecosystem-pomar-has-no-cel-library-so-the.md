---
date: 2026-12-19
read_if:
  - you are weighing pomar against a language with a CEL library
refs:
  - core/cel/cel.pmr
---

# L-T6SFZE6KIAQNHZAJ Friction (ecosystem): pomar has no CEL library, so the evaluator was written from scratch

## Observation
U-YXL6UXBTDOJOZX52 found no CEL library for pomar and none with a C ABI: the implementations found are C++ (cel-cpp, with a Rust wrapper), Go, Rust and TypeScript (skelly's), each needing a C wrapper of our own to call from pomar. The evaluator took about 1,100 lines of pomar.

## Why it matters
Evidence for the language evaluation: a missing ecosystem piece cost real code, but a bounded amount.
