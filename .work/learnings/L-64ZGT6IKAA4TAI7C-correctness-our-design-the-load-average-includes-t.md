---
date: 2026-12-19
read_if:
  - you write or change a quiet-host rule or judge a recorded load
refs:
  - bench/runner/main.pmr
  - content/bench/hosts.json
---

# L-64ZGT6IKAA4TAI7C Correctness (our design): the load average includes the bench's own load

## Observation
Our design: the one-minute load average rises by the bench's own load over a four-thread run, from 0.25 to 0.56.

## Why it matters
A quiet-host rule can judge only the load before a run; the load after is recorded, and noise is judged by the spread of the repeats.
