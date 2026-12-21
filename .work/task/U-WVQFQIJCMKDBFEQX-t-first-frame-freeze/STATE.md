---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A play run's report says when its longest frame fell, counted from the first frame, and what part of the frame it was spent in
  - The cause is shown by a cold and a warm shader cache on Mesa, or named otherwise from measurements
  - The work that caused it is done before the client joins the host, so that a cold start's first frames in battle are not stalls
---

# task/t-first-frame-freeze

## Purpose
The owner's client on turd1 (Mesa, Iris Xe) froze for one 4.4 s frame before the clash, long enough for the host to hand the avatar to the AI. A cold shader cache after new shaders is the suspect. The client should do such work before it joins.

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
