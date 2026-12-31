---
date: 2026-12-19
read_if:
  - a program's output is read by another process or a driver script
  - a program logs while it runs threads
refs:
  - dev/battle/main.pmr#main
  - server/main.pmr#main
---

# L-GDSGKC43TNDNTCXZ Friction (library): println is buffered to a file with no flush in std, so a program another process waits on writes to stderr

## Observation
Library (std, not the language): println is buffered when stdout is a file and std has no flush, so the driver never saw the program's "ready" line. stderr is unbuffered, so the dev program reports its state through eprintln. An eprintln after it empties the buffer too, so a line that belongs on stdout, such as the one a host's owner sends to friends, comes out as soon as any status line follows it. The runtime has a flush, which std/process calls before it spawns a child (pomarlang std/process.pmr#Child.spawn), but it is not public: binding its symbol ourselves works and would lean on an internal name.

While a spawned thread runs, the runtime collects each thread's output in a 4 KB buffer that only the end of a print call empties (pomarlang rt/rt.c). println and eprintln end their call; std/log, writing through Writer.Stderr.put_str, never does, so a main thread's log lines are lost while the host thread runs (strace shows no write). Status lines therefore go through eprintln too.

## Why it matters
Any program a script waits on, or that logs while threads run, has this trap; a std flush would remove the convention that status goes to stderr.
