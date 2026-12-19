---
date: 2026-12-19
read_if:
  - you are judging campaign or rules performance, or whether pomar's C output limits it
refs:
  - core/cel/vm.pmr
  - core/campaign/campaign.pmr
---

# L-B5HJVZ4LDHNSWO2Q Performance (our design): the daily tick used 6% of its budget because rules are compiled bytecode over flat arrays

## Observation
In U-YXL6UXBTDOJOZX52 the daily tick (1,000 settlements, 500 parties, ~20,000 rule evaluations) ran at p99 3.1 ms against a 50 ms gate, and the evaluator at 16.5 million conditions/s against 1 million. Pomar's release code (C at -O2) did not limit it.

## Why it matters
The headroom comes from our design (rules compiled at load to typed bytecode, a flat-array world), not from the language, so the budget leaves room for a wider vocabulary.
