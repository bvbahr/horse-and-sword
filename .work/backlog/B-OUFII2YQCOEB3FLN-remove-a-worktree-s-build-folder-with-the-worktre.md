---
created: 2026-12-20
---

# B-OUFII2YQCOEB3FLN Remove a worktree's build folder with the worktree

## Why
Each worktree leaves its own build folder under `HAS_BUILD` after the worktree itself is gone, and `HAS_BUILD` held over 270 folders on gpc21 on 2026-12-29. Nothing else removes them.

## Done-when
- removing a worktree the project's way also removes its build folder

## Notes
Found closing U-JR4D372GJRYUOAZP. The commit hook's copies of what is staged are no longer part of this: each run removes its own.
