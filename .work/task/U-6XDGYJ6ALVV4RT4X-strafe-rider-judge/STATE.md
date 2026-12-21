---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - The host re-clamps a mounted striker's believed facing to its horse's heading within the torso turn; a test shows a rider's blow behind it misses
  - Client and host take a rider's heading the same way (the host's rule, body_turns_mps), so an honest rider is never refused
  - Tests cover the host's stance pace cap and the mounted clamp
  - 'The smoke strike step is deterministic: its avatar cannot be reached during the script, and it asserts the host''s verdicts came back (hit + stopped + missed >= 1)'
  - t-strafe-stance's Evidence carries only current numbers
---

# task/strafe-rider-judge

## Purpose
Close what the strafe stance's review left open: a rider's blow bounded by its torso turn on the host, and a smoke strike check that cannot flake

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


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
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
