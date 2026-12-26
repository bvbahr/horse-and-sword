---
created: 2026-12-26
---

# B-2DBFYYYSY7FWJRYD A merge that commits by itself runs the check

## Why
`git merge` that commits by itself runs no check: git asks the `pre-merge-commit` hook there, and we have only `pre-commit`. A merge that brings two sound branches together wrongly is then seen first on GitHub. The drive merges with `--no-commit`, which does run it, so this guards everyone else.

## Done-when
- A merge that commits by itself runs what a commit runs

## Notes
Support work. Found while main was brought into the branch of the scene's size.
