---
status: accepted
date: 2026-12-19
read_if:
  - you are grouping units into waves or reordering M0
refs:
---

# D-YXRECRDVY7QL7TCF M0 waves hold only independent slices; the foundation wave is dissolved

## Context
Re-review of the M0 restructure, 2026-12-19. A wave is done when slices that do not depend on each other are all integrated, but the foundation wave held s-bench-runner that needs s-toolchain, and the integration wave held s-evaluation that reads every other slice.

## Decision
s-toolchain runs first and s-evaluation last, both directly under the milestone. The bench runner moves into core-spikes. The now-empty foundation wave is dissolved.

## Why
A wave that hides an order between its slices hides the critical path. The order is s-toolchain, then wave/core-spikes, then wave/integration, then s-evaluation.

## Consequences
The time box starts when s-toolchain enters execute.
