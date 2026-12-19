---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are about to write tests or set a slice's verification
  - you plan CI or the static-analysis gate
refs:
---

# D-JRJWNE62AE7672X7 Minimal unit tests while the design is fluid

## Context
Owner's direction in chat, 2026-12-19, while M0 was being planned.

## Decision
Unit tests cover only the most important features, where a silent break is costly. Everything else is guarded by checks that do not pin the implementation.

## Why
Much will change during early development. A large unit-test suite would pin code that is about to change anyway, and would turn every redesign into test churn.

## Consequences
The cheap guards carry most of the load: static analysis, content validation at load (bad content fails loudly, per the pillars), a few headless smoke runs of the real game, and the spike benches. Unit tests are kept for the few things that must not break silently, such as save and restore, the determinism the netcode relies on, and the rule evaluator's semantics. Spike code needs no unit tests unless one of those applies. The balance is revisited when the design settles.
