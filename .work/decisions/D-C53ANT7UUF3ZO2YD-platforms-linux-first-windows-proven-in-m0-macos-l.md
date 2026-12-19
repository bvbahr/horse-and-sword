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
Windows is the main unproven risk of the provisional language, so it is tested early, while macOS can wait.

## Consequences
Platform-specific code is kept minimal and Windows is built and run early, so it cannot become a late surprise.
