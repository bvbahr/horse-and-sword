---
date: 2026-12-30
read_if:
  - you measure what a change to fighting bodies costs to draw
refs:
  - mise-tasks/bench/gate
---

# L-OS6TUBTUWLVXXMLE The 5,000-man render bench has no fight in it, so what fighting costs shows only in the render gates

## Observation
The 5,000-man render bench draws a drill in which nobody fights, so its reactions are off and it shows nothing of what they cost. The render gates fight, and there the reactions cost at most 0.05 ms of the pose's p99, less than two runs of one build differ by.

## Why it matters
A cost that comes only with fighting passes the render bench unseen. Compare the gates with `mise run bench:gate --compare`, on the bench host, since gpc21's own load moves its p99 by more than such a change does.
