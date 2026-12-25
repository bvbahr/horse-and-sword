---
date: 2026-12-25
read_if:
  - you must show that a change costs no more than a few percent
refs:
  - content/bench/hosts.json
---

# L-ZA6EWFNM66OB2WIJ A shared host cannot tell two builds 2 % apart; a quiet one does in two runs each

## Observation
On the shared host, wall times of two builds run one after the other differ by more than the 2 % they were to be told apart by, however often they are repeated. Both builds at the same time on one core narrow it, since they then share what disturbs them. On the quiet rob1.lan two runs each settled it: runs of one build lay 0.10 ms apart, the builds 0.41.

## Why it matters
A bound of a few percent is judged on the quiet host and nowhere else. A day of repeats on the shared one gave no answer that a quarter of an hour there did.
