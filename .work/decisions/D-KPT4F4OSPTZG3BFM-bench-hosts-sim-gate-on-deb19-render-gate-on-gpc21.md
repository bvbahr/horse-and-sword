---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are running, scripting or judging a benchmark, or choosing a bench host
refs:
  - content/bench/hosts.json
supersedes:
  - D-BRYEKRIMZ7M5HZVM
---

# D-KPT4F4OSPTZG3BFM Bench hosts: sim gate on deb19, render gate on gpc21

## Context
Owner's bench-host answer `split-quiet`, 2026-12-19, with the comment that benchmarks are only run periodically, not on each merge. It supersedes the choice of gpc21 alone, which is shared and loaded, so its CPU numbers are noisy. The gates themselves are D-BL4EQ7G7ZG3F3M3I. When this was decided another user's process held most of gpc21's VRAM; the owner has since freed the GPU, and gate runs show about 210 MiB used.

## Decision
The sim gate is measured on deb19, a quiet low-end host, with benches run as agent1@deb19.lan over ssh. The render gate is measured on gpc21's GPU with the host server and the client together, under a quiet-host runner that waits for low CPU load up to a timeout, repeats runs and voids noisy ones. Benches run periodically, not on each merge. The owner's laptop turd1 is checked by hand at lower settings, with no gate.

## Why
The sim number needs a quiet machine, and deb19 is one. The render gate needs a GPU that can do it, measured the way a player's host runs. The 8 ms bar is the one set when gpc21 was the reference; on deb19's four low-end threads, the weaker host, it is the tighter test, which suits a host that also runs a client. Running only periodically keeps the shared hosts free.

## Consequences
Both hosts run the quiet protocol of content/bench/hosts.json (wait for low load, repeat, void noisy runs) and differ only in transport, ssh to deb19 and local on gpc21. The risk of another process holding gpc21's GPU is enforced against: the render host's probes hold a run back while VRAM is above 2048 MiB or a compute app is on the GPU.
