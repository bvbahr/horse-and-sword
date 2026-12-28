---
date: 2026-12-28
read_if:
  - adding baked tables or large arrays loaded by Content.load during live content reload
refs:
  - core/battle/forms.pmr#BAKE_BYTES_MOST
  - core/battle/content.pmr#Content.load
---

# L-PYHS3RO4WOLFFFI2 Enforce a pre-allocation byte budget on baked contact tables loaded inside the 32 MiB reload arena

## Observation
Live content reload calls Content.load inside a fixed 32 MiB reload arena, so unbounded baked contact tables generated from adversarial or large mod shape documents can exhaust the reload arena and crash the host.

## Why it matters
Validating the total baked byte footprint against an explicit constant budget (BAKE_BYTES_MOST) before allocating arrays fails closed with a clean content refusal instead of an out-of-memory abort during live reload.
