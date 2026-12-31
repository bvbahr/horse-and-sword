---
date: 2026-12-30
read_if:
  - you measure what a change to fighting bodies costs to draw
  - you measure what a change to the drawing saves the graphics card
refs:
  - mise-tasks/bench/gate
---

# L-OS6TUBTUWLVXXMLE The 5,000-man render bench has no fight in it, so what fighting costs shows only in the render gates

## Observation
The 5,000-man render bench draws a drill in which nobody fights, so its reactions are off and it shows nothing of what they cost. The render gates fight, and there the reactions cost at most 0.05 ms of the pose's p99, less than two runs of one build differ by.

## Why it matters
A cost that comes only with fighting passes the render bench unseen. Compare the gates with `mise run bench:gate --compare`, on the bench host, since gpc21's own load moves its p99 by more than such a change does.

The gate `render_gate` hides a cost of its own: its camera stays far from the men, so the field and the sky are most of the card's frame. In `render_gate_crush` the camera goes in among them and their surfaces, shaded several times over, are most of it. On a weak card that is the worst case, so judge there what the card pays.
