---
date: 2026-12-19
read_if:
  - you add a way to signal a running program
  - you port the dev loop to another platform
refs:
  - dev/battle/main.pmr#main
  - dev/loop.sh
---

# L-5NYOI4FDPSFP2PMK Friction (library): std has no signal handling, so a restart request is a file polled once per tick

## Observation
Library: with no signals in std (see L-23CA2RHMCKIAM2L7), the restart is asked for through a file the program polls once per tick, which costs up to one tick of latency (33 ms at 30 Hz) and was most of the save's 40 to 70 ms. The driver is bash, so Windows would need its own. A signal would need FFI.

## Why it matters
The poll is portable in the program but not in the driver; a faster or platform-free request needs FFI or a std addition, which is a cost to weigh in the FFI evaluation.
