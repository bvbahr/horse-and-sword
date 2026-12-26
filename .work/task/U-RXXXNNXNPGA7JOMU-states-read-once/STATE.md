---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A soldier's states are read once a frame
  - Every view the client writes over a served battle is the one it writes today, bit for bit, from the same snapshots
  - The time saved at 5,000 soldiers is measured, main and branch taking turns
---

# task/states-read-once

## Purpose
What a frame is to show grows (bodies that react to a hit, blows that count where they touch), and its time does not: working out what each soldier does should not read the same states over and over.

## Scope
In: what the client reads from the snapshots' history for each soldier each frame.
Out: how the history is laid out; placing and turning limbs; anything that changes what is drawn, felt or told.

## Context & constraints
- The figures in the origin are of 2026-12-24 and the code has moved since: the cost is measured first, and the unit ends without a change if there is less than 0.2 ms in it.
- steps-back-at-a-halt and own-blow-told wait for the owner and change the same file.

### Origin
Promoted from backlog: B-56WUKLIEEPZJKQEI The client reads what each soldier does twice a frame

### Why
Reading what each soldier does for a frame costs 2.5 to 3.0 ms in the crush on deb15.lan, against 1.7 at 2d7f59f, in every scene and even when nothing is drawn: `fight_of` reads again the states that `view` has just read, three to four reads of ten arrays each a soldier. By the reviewer's estimate one reading saves 0.7 to 1.2 ms a frame at 5,000.

### Done-when
- A soldier's states are read once a frame, and the time saved is measured

### Notes
- From the review of the cheaper frame (2026-12-24). The next ones, placing and turning limbs, would give 0.5 to 1 ms. The two together do not bring the crush back to what it cost at 2d7f59f; whether it must is for the gate to say (U-7AEHCJFH7PQATUOG).


## Next
A worker measures and builds it on the branch states-read-once (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-states-read-once.md); then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
