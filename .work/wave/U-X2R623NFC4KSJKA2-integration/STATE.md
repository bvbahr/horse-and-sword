---
phase: execute
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - Each integration slice is integrated with its report written
---

# wave/integration

## Purpose
The spikes and the evaluation that need the sim: netcode, the state-preserving restart, the render gate with the host server, Windows and the written evaluation.

## Scope
In: s-net, s-loop, s-render-gate, s-windows, s-evaluation.
Out: New spikes. Anything not named here waits for a later milestone.

## Context & constraints
All of these need the battle sim to exist, and s-evaluation is drawn from every slice's findings, so the wave runs after the core spikes.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 owner: windows-client answered looks-right on drive-calls/2026-12-19c: the Windows build's shots of the stub march look as on Linux
