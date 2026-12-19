---
date: 2026-12-19
read_if:
  - putting work on a thread; making the host multi-threaded; evaluating pomar's threads
refs:
  - core/net/serve.pmr
---

# L-YIIHWFQG5A7WSGL2 A thread pomar spawns cannot allocate, so a host thread is given its arenas and workers

## Observation
A spawned thread runs a plain *fn, which cannot be #alloc: it can neither make arenas nor spawn Runner workers. The single-player host steps the sim on one thread (crush tick p99 2.7 ms against 33).

## Why it matters
A multi-threaded host must receive its workers and arenas from main. Language friction, not our design.
