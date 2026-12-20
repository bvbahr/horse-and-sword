---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - a save taken mid-order with avatars resumes to the same state hash as the uninterrupted run
  - a save taken mid-order with avatars, melee and the AI resumes to the uninterrupted run's per-tick digest, at 1 and 4 threads
  - after a save and resume on the headless host, each returning player gets their seat back by their key, and the formations they ordered keep their orders
  - a host session refuses a save whose content digest differs, with a reason, unless the host passes its agreement; the dev loop restores onto edited unit numbers
---

# slice/s-battle-save

## Purpose
A battle saved mid-order with avatars, melee and the AI in it resumes to the uninterrupted run's state hash; its players get their seats back by their lasting keys; a save made under other content is refused by a host unless the host agrees, while the dev loop moves onto edited numbers

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-27IGN5GZWZOI2E7T Battle save and resume hold formation orders and avatars

### Why
Orders and avatars now carry state across ticks that save format version 2 does not hold (L-WOHG5J7H6X2YY4HE), so a resumed battle would lose them.

### Done-when
- a save taken mid-order with avatars resumes to the same state hash as the uninterrupted run

### Notes
- s-own-troops (U-3ZFYSTONISS7QVXW) adds more state the next tick reads that the save (v3) leaves out: Formation.held, and each Player's fallen_at, fell_x, fell_y and the agent it switched to. Only dev/battle saves today, and it seats no players, so nothing is lost yet; slice 8 (s-battle-save) needs it.
- s-ai-side (U-A3R2HBEM74CYXXJN) adds more for the save: each Formation's seat and commander (the AI is commander -1), the AI's Commander.committed (a committed reserve stays in), and Room.outcome. Room.start is taken from session::standing at open, so a room opened on a resumed world would judge 'lost' against the resume-time numbers, while Commander.line_start reads the content's counts; the save must keep the start so both agree.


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
