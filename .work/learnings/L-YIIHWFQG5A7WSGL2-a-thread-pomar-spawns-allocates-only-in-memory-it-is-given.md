---
date: 2026-12-19
read_if:
  - putting work on a thread; making the host multi-threaded; evaluating pomar's threads
refs:
  - core/net/serve.pmr
---

# L-YIIHWFQG5A7WSGL2 A thread pomar spawns allocates only in memory it is given, and cannot start threads

## Observation
A spawned thread allocates freely in any arena or heap its argument carries, and uses its own 64 MiB stack. What it cannot do is #alloc: take new memory from the OS, so make an arena, or spawn a thread, since spawn is #alloc. The single-player host thread therefore could not start the sim's Runner workers, and steps the sim on one thread (crush tick p99 2.7 ms against 33).

## Why it matters
This is pomar's rule that only setup takes memory from the OS (no growth after setup), applied to threads, not a defect: a multi-threaded host has its arenas and workers made by main and passed in. It costs one extra layer of setup, which Rust would not ask for; it also rules out a whole class of unbounded growth.
