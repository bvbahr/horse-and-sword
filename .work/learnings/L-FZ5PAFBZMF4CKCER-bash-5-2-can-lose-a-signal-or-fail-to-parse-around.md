---
date: 2026-12-30
read_if:
  - you write a bash script that traps INT or TERM
  - a script now and then ignores Ctrl-C, or ends with an unexpected EOF it does not have
refs:
  - dev/smoke-resume.sh
  - mise-tasks/smoke
---

# L-FZ5PAFBZMF4CKCER bash 5.2 can lose a signal, or fail to parse, around a $(...) in a script with traps

## Observation
bash 5.2.37, seen in its source, in probes and in our smoke scripts. In a script with traps on INT or TERM, an INT that comes while bash reaps the child of a `$(...)` is dropped, and the script runs on. A trap that comes due just as a `$(...)` starts is read as a part of it: "unexpected EOF while looking for matching `)'", exit 2. A busy machine widens both windows: 7 of 2707 signals sent at random moments went wrong, and none of 2603 once the scripts ran their children with `&` and `wait` only.

## Why it matters
The smoke tests failed now and then through no fault of the code, and a smoke run could ignore Ctrl-C. A script that must stop for certain holds no `$(...)` and no `<(...)` while its traps stand, or is written in Python (D-I6WPQ446W2MWBGAS). The landing, check and gate scripts have such traps too, and nobody has looked at them for this.
