---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are running, scripting or judging a benchmark, or choosing a bench host
refs:
supersedes:
  - D-BRYEKRIMZ7M5HZVM
---

# D-KPT4F4OSPTZG3BFM Bench hosts: sim gate on deb19, render gate on gpc21

## Context
Owner's bench-host answer `split-quiet`, 2026-12-19, with the comment that benchmarks are only run periodically, not on each merge. It supersedes the choice of gpc21 alone, which is shared and loaded, so its CPU numbers are noisy. The gates themselves are D-BL4EQ7G7ZG3F3M3I. Another user's process holds most of gpc21's VRAM, which is a known risk outside our control.

## Decision
The sim gate is measured on deb19, a quiet low-end host, with benches run as agent1@deb19.lan over ssh. The render gate is measured on gpc21's GPU with the host server and the client together, under a quiet-host runner that waits for low CPU load up to a timeout, repeats runs and voids noisy ones. Benches run periodically, not on each merge. The owner's laptop turd1 is checked by hand at lower settings, with no gate.

## Why
The sim number needs a quiet machine, and deb19 is one. The render gate needs a GPU that can do it, measured the way a player's host runs. The 8 ms bar on deb19's four low-end threads is deliberately tighter than the bar the owner set on gpc21, which suits a host that also runs a client. Running only periodically keeps the shared hosts free.

## Consequences
The bench runner needs two modes, ssh to deb19 and the quiet-host runner on gpc21. The risk that gpc21's VRAM stays held by another process is accepted and watched.
