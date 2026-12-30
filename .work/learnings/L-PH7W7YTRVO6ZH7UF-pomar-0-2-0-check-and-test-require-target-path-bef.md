---
date: 2026-12-30
read_if:
  - Running pomar check or pomar test with --os or --deny-warnings flags
refs:
  - mise-tasks/check/_default
  - mise-tasks/check/tests
---

# L-PH7W7YTRVO6ZH7UF Pomar 0.2.0 check and test require target path before flags

## Observation
In `pomar 0.2.0`, placing flags before the target path misparses CLI arguments: `pomar check --os <os> --deny-warnings .` prints usage and exits 0 without checking anything, and `pomar test --deny-warnings <path>` runs the full `.` suite alongside the named file.

## Why it matters
Always place the target path before flags when invoking `pomar check` or `pomar test` in tasks, hooks, scripts, and worker verification gates so cross-OS warning checks never pass vacuously and targeted test runs stay fast. Stops applying if an upstream Pomar release changes its CLI parser to accept interleaved flags before positional paths.
