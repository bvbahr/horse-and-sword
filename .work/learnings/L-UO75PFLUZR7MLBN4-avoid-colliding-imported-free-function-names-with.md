---
date: 2026-12-28
read_if:
  - writing or importing helper functions in Pomar modules that also call struct methods
refs:
  - core/battle/forms.pmr#Forms.load
---

# L-UO75PFLUZR7MLBN4 Avoid colliding imported free-function names with Pomar struct methods under UFCS

## Observation
In Pomar, method-call syntax resolves to an imported free function when one matches the name, silently shadowing a struct method or failing compilation if the free function expects a different mutability or signature.

## Why it matters
When refactoring code across shared core modules, importing a helper whose name collides with a method name can alter dispatch or produce confusing mutability errors at every call site. Keeping free-function helper names distinct from receiver method names avoids accidental shadowing.
