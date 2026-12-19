---
created: 2026-12-19
---

# B-6FUBAF76652VJZNI The pre-commit check leaves a build folder behind on every commit

## Why
Every commit's check runs in a fresh snapshot folder, and mise keys build output by the checkout's path, so each commit leaves a build folder under /scratch/$USER/horse-and-sword that nothing removes; about fifty piled up in one day.

## Done-when
- The pre-commit check reuses one build folder, or removes its own when it ends

## Notes
Seen in .githooks/pre-commit (the snapshot from mktemp) and mise.toml#HAS_OUT (config_root hashed). The snapshot folder itself is removed; its build folder is not.
