---
date: 2027-01-01
read_if:
  - a pomar program hangs as it prints or as it ends, or its last lines are missing
  - you test what a program does with its output held, or count its threads
refs:
  - core/c/lines.c
  - client/console_linux_test.pmr
  - toolchain/check-prints.sh
---

# L-6F5GEYGZ6PIPQNH4 pomar's print and its exit share one lock, so one line that nobody reads stops every thread and the end

## Observation
pomar takes one lock for the whole process around each write to either stream, and takes it again as the program ends. A thread stuck in a write therefore stops every other thread at its next line, whatever stream it goes to, and keeps `os::exit` and a return from `main` from ending the program. On Windows that is a click into the classic console; Windows Terminal holds nobody.

A full pipe shows the same on Linux without a terminal: `dd` fills the program's own standard output before it starts. What the pipe holds has to be asked for (`F_GETPIPE_SZ`), as a user with many pipes open is given smaller ones.

A thread that writes the lines is started by the first line and stays. A test that counts threads says a line before it counts, or it finds one too many whenever this thread's line happens to be the first.

pomar prints by a method as well (`x.println()`), which a check that looks for `println(` alone lets through.

## Why it matters
The fault was seen only once text was selected in a real console on GitHub's Windows runner: every test and every trial with its output in a file had passed.
