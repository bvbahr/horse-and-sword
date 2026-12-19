---
phase: finalize
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - Each spike slice is integrated with its report written
  - The battle sim has landed by about week 1.5 of the time box, since the integration wave builds on it
---

# wave/core-spikes

## Purpose
The spikes that need only s-toolchain: the bench runner, the battle sim, the campaign daily tick and rendering against a stub server. They run in parallel.

## Scope
In: s-bench-runner, s-battle-sim, s-campaign-tick, s-battle-render.
Out: Anything that needs the sim's state, the host server or Windows: that is the integration wave.

## Context & constraints
These three do not depend on one another. s-battle-render uses a stub server so it need not wait for the sim.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Every spike is integrated with its report in its unit's Evidence, now in history (dp dig): s-bench-runner (merge 60cab42..cd8bece), s-battle-sim, the campaign tick (merged into the rules spike, 06ac6dc), s-battle-render (d50129a, gate b24b8d6). The battle sim landed on day one of the time box (2026-12-19), well before week 1.5; s-net and s-windows built on it.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped wave/spikes → wave/core-spikes
- 2026-12-19 phase initialize → execute
- 2026-12-19 slice/s-campaign-tick finalized: daily tick p99 3.1 ms (gate 50), evaluator 16.5M conditions/s (gate 1M), bubble reactions 0.15 ms per frame (gate 2)
- 2026-12-19 phase execute → finalize
