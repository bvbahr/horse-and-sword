---
status: accepted
importance: structural
date: 2026-12-29
read_if:
  - you add or change file writing or atomic replacement in a dev tool CLI under dev/
refs:
  - core/save/disk.pmr#write_lasting
---

# D-O744GEXNQVGFJVQU Offline dev CLIs reuse core/save/disk with directory-scoped outputs

## Context
Offline developer tools under `dev/` occasionally regenerate one or two JSON files under `content/` inside a git checkout. Building a separate cross-platform C filesystem shim and multi-file backup/rollback engine inside `dev/fit_arms/` produced over 8,000 lines of OS-specific code with subtle cross-platform unlink, hard-link, and rollback failure modes.

## Decision
Offline dev CLIs write generated files into a single `--out-dir` using fixed basenames and reuse `core/save/disk::Place.apart` with `core/save/disk::write_lasting` (`os::Mode.Default`) after preparing and validating every output completely in memory.

## Why
`core/save/disk` already provides independently reviewed, cross-platform durable atomic single-file replacement across Linux, macOS, and Windows. Fixing output basenames inside one directory eliminates arbitrary cross-path aliasing and backup collisions by construction, while git checkout remains the recovery boundary if a second write fails after the first succeeds.

## Consequences
Dev tools stay pure Pomar with zero duplicate C filesystem shims, keep review surface small, and clearly report both target paths on partial multi-file write failure so the developer can restore cleanly from git.
