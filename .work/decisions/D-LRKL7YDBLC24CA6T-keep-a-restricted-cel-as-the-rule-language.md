---
status: accepted
date: 2026-12-19
read_if:
  - you are changing the rule language, its types or error semantics
  - you are weighing an existing CEL library against our own evaluator
refs:
  - core/cel/cel.pmr
  - core/cel/vm.pmr
  - core/cel/parse.pmr
---

# D-LRKL7YDBLC24CA6T Keep a restricted CEL as the rule language

## Context
s-campaign-tick (U-YXL6UXBTDOJOZX52) needed a rule language for mod conditions and effect arguments (D-OXAJUIKOOHG66WDQ). Pomar has no CEL library and no CEL implementation with a C ABI was found (cel-cpp is C++ with a Rust wrapper, other implementations are Go, Rust and TypeScript, skelly's among them; mork has only decision records), so each would need a C wrapper of our own, so an evaluator had to be written here.

## Decision
Keep a restricted CEL: CEL's grammar, precedence and error semantics, with deliberate deviations: int and double meet by converting the int, doubles are IEEE with a finiteness check where they leave as effect arguments, archetype names are the only strings and are kind-checked, `math.least`/`greatest` take two arguments, and there are no lists, maps, macros or further types. The spike's report lists them in full.

## Why
Familiar semantics keep mod rules checkable and deterministic, and a small typed subset compiled at load to bytecode ran 16x past the throughput gate and let content validation reject bad rules with file, place and reason. Every deviation removes something a campaign rule did not need.

The owner chose this over a one-day comparison with a CEL library (2026-12-19), accepting that we maintain the evaluator and that its departures from CEL show to modders who know CEL.

## Consequences
Status is proposed: the owner has an open question, whether to also measure an existing Rust CEL crate behind our own C wrapper against this subset, before the choice is final. Until that comparison is made, the evaluator is ours to maintain, and widening the subset is a change to it.
