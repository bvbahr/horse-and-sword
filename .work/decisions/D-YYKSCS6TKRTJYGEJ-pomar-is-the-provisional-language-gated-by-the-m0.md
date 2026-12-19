---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are choosing a language, a dependency or a toolchain, or judging the M0 exit
refs:
---

# D-YYKSCS6TKRTJYGEJ pomar is the provisional language, gated by the M0 spike

## Context
The owner chose this on 2026-12-19 in the kickoff sheet. pomar gives the fast edit-run loop and strong C interop, while its ecosystem risks (rule evaluator, netcode, serialization, Windows) are tested first, when switching is still cheap. Pillars, content, design and measurements carry over to a fallback; spike code does not.

## Decision
pomar is the provisional implementation language. A time-boxed spike milestone (M0, about four weeks) gates it, and the owner judges the exit. The gate judges only failures the language causes: a battle that misses its budget with its hot loop in C would miss it in Rust too, which is a design problem. The fallback is Rust.

## Consequences
Spike code may be thrown away at the gate; everything else must stay language-neutral so a move to Rust is cheap.
