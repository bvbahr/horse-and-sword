---
date: 2026-12-19
read_if:
  - writing commands for the owner to run; judging performance on weak hardware
refs:
  - content/render/scenarios/crush_1k.json
---

# L-FXA3JBU3CBDUFSKN The owner's laptop turd1 runs Debian 13 on Intel Iris Xe, and its shell is not POSIX

## Observation
The owner ran our POSIX command through bash -c. The integrated GPU drew 1,000 agents at about 1.1 ms a frame.

## Why it matters
Hand instructions need wrapping for a non-POSIX interactive shell; weak hardware is far from the frame budget in M0.
