---
date: 2026-12-29
read_if:
  - writing Python 3.13 CLI scripts imported directly via importlib.util.spec_from_file_location in unit tests
refs:
  - dev/smoke_run.py#_Part
  - dev/smoke_run_test.py#_load_smoke_run_module
---

# L-JETARBF7HG2Z6M4I Avoid @dataclass with postponed annotations in spec_from_file_location CLI scripts

## Observation
Combining `from __future__ import annotations` with `@dataclass` in a Python 3.13 CLI script loaded via `importlib.util.spec_from_file_location` without registering `sys.modules[spec.name] = mod` fails during module execution inside `dataclasses._is_type` with `AttributeError: 'NoneType' object has no attribute '__dict__'`.

## Why it matters
Using plain `__slots__` classes in standalone CLI scripts keeps them directly loadable by unit tests without mutating `sys.modules`. Revisit only if Python changes `dataclasses` deferred-annotation lookup or scripts drop `from __future__ import annotations`.
