---
date: 2026-12-30
read_if:
  - modifying core/battle/strikes.pmr broadphase bounds, Area.of, or writing cross-layer tests importing runner.pmr or session.pmr
refs:
  - core/battle/strikes.pmr#first_touch
  - core/battle/strikes.pmr#Area.of
  - core/net/session_test.pmr
---

# L-PGKD3KJSU2NSV746 Use max(widest_m, farthest_m) for clash=true broadphase and place cross-layer runner tests in downstream companion tests

## Observation
Two structural constraints surfaced while implementing `core/battle/strikes.pmr` and its determinism tests: under `D-ENMXGY6ZVKDLQPSP` Rule 2 (`clash = true`), non-guarding defender weapon shafts extend to `forms.farthest_m`, which exceeds `forms.widest_m` and caused broadphase misses whenever `Area.of` budgeted only `widest_m`; and Pomar companion `*_test.pmr` files compile inside their companion module's scope, so importing downstream `runner.pmr` or `session.pmr` from `core/battle/strikes_test.pmr` triggers an import cycle.

## Why it matters
Any future broadphase bound for `clash = true` contact sweeps must budget `max(forms.widest_m, forms.farthest_m)` alongside `span_far_m` and dynamic per-tick travel `went_a + w.max_went_m`, and cross-layer runner/session determinism tests belong in the downstream module's companion test (`core/net/session_test.pmr`) rather than `strikes_test.pmr`. These rules hold while `strikes` checks weapon-shaft clashes and Pomar compiles companion tests in-module.
