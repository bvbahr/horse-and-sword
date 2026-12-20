---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - a seat whose client has been silent for a time set in content is freed for the AI, and a leave frees it at once
  - The AI side commands every one of its formations through the same orders path as a player (orders::apply under session::may_order), deterministically, so the 1- and 4-thread hashes agree with it playing
  - A seat with no player, or whose player went silent or left, has its formations commanded by the AI until a player takes the seat again, which then hands them back
  - The battle ends when one side is beaten, with a result the host decides from content-set rules, and every client shows it
  - The sim stays within 8 ms at p99 on deb19 at 1 thread on coop with the AI commanding
  - In a run on coop, the AI's side visibly fights (moves to engage, holds a line, commits reserves), shown in screenshots, and its look and feel goes on the owner's playtest list
---

# slice/s-ai-side

## Purpose
The players fight an AI side that commands its own formations, the AI keeps an empty or abandoned seat's troops fighting, and the battle ends with a result

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-KIWYQ4OHRSNCR76X Free a silent player's seat: a silence timeout and a leave message in Seating

### Why
TODO: the need or problem, and who has it.

### Done-when
- a seat whose client has been silent for a time set in content is freed for the AI, and a leave frees it at once

### Notes
For M1 slice 7 (s-ai-side). `Seating` has no silence timeout, so a client that goes away holds its seat (`Place.peer`) until the host ends; `leave` would be a new message kind after KIND_REFUSE. The timeout is the real mechanism and leave only speeds it up (D-UMJTEI2HUZCMKOKL). Found in U-QTPFPC4R5OD27VSN.


## Next
Hooks from s-own-troops: the AI drives a formation through orders::apply and session::may_order with a commander of -1 for an AI formation; session::hold_commanded holds only seats' formations, so releasing an empty seat's formations means clearing held and handing them to the AI; Formation.commander is where an AI or a player takes a seat's formations over.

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
