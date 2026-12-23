---
date: 2026-12-23
read_if:
  - you add a mise task the Windows workflow runs
refs:
  - .github/workflows/windows.yml
---

# L-TPRLC6HM7ALLVMP7 Toolchain: mise runs extensionless bash file tasks on the hosted Windows runner, through Git Bash

## Observation
With msvc-dev-cmd and mise 2026.12.2 on windows-latest, `mise run` ran a task's depends first and then its `_default` file under Git Bash 5.3, handed over arguments with spaces intact, and passed on a non-zero exit. The MSVC environment reaches the task, so pomar builds from it.

## Why it matters
The tasks need no .ps1 twins: one bash file serves Linux and Windows.
