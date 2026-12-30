---
date: 2026-12-29
read_if:
  - you rebase a branch that bumps core/save/header.pmr#VERSION onto main
refs:
  - core/save/header.pmr#VERSION
---

# L-C2GBSAM7VDN2D43G Verify core/save/header.pmr VERSION after rebasing across concurrent save bumps

## Observation
When a feature branch and main both increment core/save/header.pmr VERSION from N to N+1, git rebase silently auto-merges the identical line with zero conflict, leaving two incompatible save layouts sharing version N+1. Checking header.pmr explicitly after rebase and advancing to N+2 with a stale-version rejection test for N+1 prevents silent format collisions.

## Why it matters
Two different save formats sharing the same VERSION bypass OtherVersion detection and fail mid-decode or misread persisted state on resume.
