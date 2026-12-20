---
phase: execute
parent: U-YJ6CNRIV5QN6V5WU
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - From the fall, the screen says which key watches from the free camera and how long until a soldier is taken, and while flying which key takes a soldier; the text comes from the bindings and content
  - The owner, who was not offered the choice, finds it on a real display
  - check and smoke pass
---

# task/t-fall-prompt

## Purpose
A fallen player sees that they can choose between a soldier and the free camera, and when a soldier will be taken

## Scope
In: a line on screen from the fall: the free camera key and the seconds to the take-over; while flying, the key that takes a soldier; text from the bindings (D-4EWODMYIKPHJUIB3) and content
Out: changing the take-over rule or its 4 s; which soldier is taken

## Context & constraints
Owner on drive-calls/2026-12-20k-spectate: 'i'm not getting the option - i'm automatically put into control of another actor'. Tab (free_camera) is honoured only once client.avatar.fallen; nothing says so, and take_over_s 4 runs from the fall. The owner asked earlier: 'when dead, we should allow to choose: control next char or just free camera movement'.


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
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
