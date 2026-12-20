---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are choosing a language, a dependency or a toolchain
  - you weigh moving off pomar, or meet one of the triggers that would reopen it
refs:
  - docs/m0-evaluation.md
supersedes:
  - D-YYKSCS6TKRTJYGEJ
---

# D-IOSZ6IHYW35NDQXJ pomar is the game's language

## Context
M0 gated the provisional choice of pomar on its spikes. The evaluation (docs/m0-evaluation.md) compared pomar 0.1.2 with Rust on toolchain, friction, FFI, correctness and performance, from learnings validated against the code and the bench record. The owner made the exit call on the sheet drive-calls/2026-12-19e: keep pomar.

## Decision
pomar is the game's implementation language. Rust is no longer an active fallback; it comes back only if one of the evaluation's triggers fires.

## Why
Every M0 gate passed and no failure was the language's, with room except the order delay, 233 ms against 250 ms. The gaps pomar had are mostly paid for (a C UDP shim, a strict content reader, our own rule evaluator). Its build of tens of milliseconds is what makes the restart that keeps the battle possible, the loop the owner values most, and Rust is expected to lose it.

## Consequences
- The triggers that would reopen this are the evaluation's: a line starting with - or & ships a wrong result before our check catches it; no upstream fix or reply within four weeks of the first report, once the owner files one; a pomar release that breaks the gates with no way back but the old pin; a needed dependency with no C ABI that would take more than about two weeks to write.
- Spike code may now be kept rather than thrown away, judged on its merits.
- Two pomar-specific chores follow from the call: the statement-split check and the arm64 float flag.
