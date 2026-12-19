---
date: 2026-12-19
read_if:
  - a program's output is read by another process or a driver script
refs:
  - dev/battle/main.pmr#main
---

# L-GDSGKC43TNDNTCXZ Friction (library): println is buffered to a file with no flush in std, so a program another process waits on writes to stderr

## Observation
Library (std, not the language): println is buffered when stdout is a file and std has no flush, so the driver never saw the program's "ready" line. stderr is unbuffered, so the dev program reports its state through eprintln.

## Why it matters
Any program a script waits on has this trap; a std flush would remove the convention that status goes to stderr.
