---
created: 2026-12-26
---

# B-GRVFD7RKEQ57XNWA A Windows pack fetches no cmake

## Why
`mise run pack` fetches cmake on Windows too, where nothing uses it: SDL comes built there. It costs each Windows run a download that can fail.

## Done-when
- A Windows pack fetches no cmake, and the Linux pack still uses the pinned one

## Notes
- Support work. A tool belongs to a task whatever the system, so it takes either two tasks or a cmake of the host's on Linux.
