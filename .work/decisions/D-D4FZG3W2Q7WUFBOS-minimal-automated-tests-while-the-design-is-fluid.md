---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are about to write tests or set a slice's verification
  - you plan CI or the static-analysis gate
refs:
supersedes:
  - D-JRJWNE62AE7672X7
---

# D-D4FZG3W2Q7WUFBOS Minimal automated tests while the design is fluid

## Context
Owner's direction in chat, 2026-12-19, while M0 was being planned. A first record limited only unit tests; the owner clarified the same moment that the limit is for every kind of automated test.

## Decision
Automated tests of every kind (unit, integration, scenario, smoke, golden-output) cover only the most important features, where a silent break is costly. Everything else is guarded by checks that do not pin the implementation.

## Why
Much will change during early development. A large automated test suite, at any level, would pin behaviour that is about to change anyway, and would turn every redesign into test churn.

## Consequences
Static analysis and content validation at load (bad content fails loudly, per the pillars) are not tests and still carry most of the load. Spike benches are measurements, run periodically, not a test suite. Otherwise verification is by running the game and looking. Automated tests are kept for the few things that must not break silently, such as save and restore, the determinism the netcode relies on, and the rule evaluator's semantics. Spike code needs none unless one of those applies. The balance is revisited when the design settles.
