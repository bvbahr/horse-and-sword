---
status: accepted
date: 2026-12-19
read_if:
  - you are choosing a platform dependency, a build target or CI
refs:
---

# D-C53ANT7UUF3ZO2YD Platforms: Linux first, Windows proven in M0, macOS later

## Context
Owner's kickoff answer `platform`, 2026-12-19: Linux, then Windows.

## Decision
Linux comes first. A Windows build is proven inside M0. macOS comes later.

## Why
Windows was the main unproven risk of the language while pomar was provisional, so it is tested early, while macOS can wait. M0 proved the Windows build (L-GXIFPSDTL62FGHUQ) and pomar is final (D-IOSZ6IHYW35NDQXJ); only a real Windows GPU driver is still unproven.

## Consequences
Platform-specific code is kept minimal and Windows is built and run early, so it cannot become a late surprise.
