---
date: 2026-12-29
read_if:
  - writing or editing a mise file task that validates CLI flags or environment variables before touching disk
refs:
  - mise-tasks/smoke#main
---

# L-VNSLKVF6SPBLG56B Defer mise build dependencies inside tasks with pre-disk-write CLI validation

## Observation
`mise` executes `#MISE depends` before invoking a task script, so `--help` or invalid CLI flags and environment variables still trigger builds and write to disk.

## Why it matters
When a mise file task guarantees strict pre-disk-write validation (exit 2), invoke its build tasks inside `main()` only after CLI, environment, and path validation succeed, and run them through the task's managed process-group wrapper so `INT`/`TERM` tears down in-flight builds cleanly. This stops mattering only for tasks that do not promise zero side effects on invalid invocations.
