---
date: 2026-12-28
read_if:
  - testing post-lock TOCTOU races (hard-link, symlink, or ACL swaps between open and flock/LockFileEx) on sidecar locks
refs:
  - client/c/choices.c#pmr_choices_open_shared_prepared
  - client/choices.pmr#PreparedSharedLock
---

# L-G2OFBGCC6FHH5NPY Split sidecar lock acquisition into pre-lock and lock phases for deterministic post-lock race tests

## Observation
Exposing package-private pre-lock open/validation and lock/post-validation hooks lets a test hold a competing lock, pause cleanly after pre-lock validation, mutate the path (such as creating a hard link), and resume on atomics while exercising the exact same C validation path production uses.

## Why it matters
Sleep-based TOCTOU race tests are flaky under host load and still miss narrow windows between `open`/`fstat` and `flock`/`LockFileEx`. Splitting acquisition at the lock boundary makes post-lock rejection tests deterministic across busy CI runners without adding test-only branches inside the production validation logic. Stops being needed if lock acquisition no longer relies on a multi-step open-then-lock sequence.
