---
date: 2026-12-30
read_if:
  - you write a script or a test that runs git init, add or commit
  - a script works by hand and goes wrong from a hook, a rebase or an alias
refs:
  - toolchain/env.sh
  - toolchain/release-test.sh
  - toolchain/check-copy.sh
---

# L-5R7EESJXP7QDTJ2F Git hands GIT_DIR to what a rebase or an alias runs, so a test's own repository can turn out to be the real one

## Observation
In a linked worktree, git exports `GIT_DIR` to what `git rebase --exec` and `!` aliases run; in a main checkout, a rebase does not. A test that makes a repository of its own with `git init` and commits to it then works in the caller's. Shown in a scratch clone: five junk commits on the branch, `core.bare=true` in the config that all worktrees share, and exit 0.

## Why it matters
Changing folder does not help, since the variable wins over where a command runs. Scripts that source toolchain/env.sh are safe, as it drops what `git rev-parse --local-env-vars` lists. A test that sources nothing has to drop them itself, and a hook that needs the caller's index has to keep `GIT_INDEX_FILE` first.
