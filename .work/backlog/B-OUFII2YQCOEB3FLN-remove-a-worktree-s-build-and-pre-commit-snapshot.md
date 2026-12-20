---
created: 2026-12-20
---

# B-OUFII2YQCOEB3FLN Remove a worktree's build and pre-commit snapshot folders with the worktree

## Why
TODO: the need or problem, and who has it.

## Done-when
- removing a worktree the project's way also removes its build and snapshot folders

## Notes
Each worktree leaves its own build folder under /scratch/$USER/horse-and-sword, plus the pre-commit snapshot folder keyed by its path, after the worktree itself is gone: a bounded leak, about two folders per unit, that only ages out. Found closing U-JR4D372GJRYUOAZP.
