---
date: 2026-12-20
read_if:
  - you check that a save resumes the same battle
refs:
  - bench/save-resume/main.pmr
---

# L-5VE4ZPVFYXVXSS47 Correctness (our design): compare the final save byte for byte, not only the per-tick digest

## Observation
The per-tick digest skips the fallen (L-OPS23E2ZTBODPR3Z) and sees no formation or player state; comparing the final saves byte for byte, as save:resume does, covers all a save holds.

## Why it matters
A resume that drifts only in orders, avatars or the dead passes the digest and fails the byte comparison.
