---
phase: finalize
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
Merged; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2aed0d0, by its author (raw output and tools gpc21:/scratch/agent1/horse-and-sword/scratch/states-read-once/): place at 5,000 soldiers, old and new in turn inside one process, 600 frames a run at load 23 to 41: 221, 231, 197 us saved in the crush and 208, 247, 219 us in a walked clash, of 2.6 to 2.9 ms; one redundant read added costs 215 to 274 us. The 0.7 to 1.2 ms first guessed is disproved. Views the same bit for bit on 3,240 frames (crush, walked clash, co-op with 4 % loss and changes of seat). check, smoke, save:resume, net:hash 0x62f4b749f8746e51 pass.
- 2aed0d0 merged with main, by an independent reviewer (gpc21:/scratch/agent1/horse-and-sword/scratch/states-read-once-review/): all 3,240 frame digests equal, with every case of the span met but a newest tick that is not held; the pointers point only at place's own locals; 183 to 317 us saved over 8 runs, median 210, three below 200; check, smoke, save:resume, net:hash 0x62f4b749f8746e51 pass; steps-back-at-a-halt and own-blow-told merge cleanly on top. Low: newest_held is worth 15 us and is taken out before the merge.
- d589df6 (newest_held out, 23 lines added and 15 removed against main): 191 us saved in the crush and 234 us walked, one run each at load 42 and 74; digests equal on 3,240 frames; check, smoke, save:resume, net:hash 0x62f4b749f8746e51 pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a soldier's state handed on by value costs as much as reading it from the history again; by pointer it costs nothing (L-TPOO3MB7AGAEEG2A)
- [x] backlog: the state at the newest tick is still a third read for 92 % of the soldiers a frame (B-YSTFPZJFF5HNWG3C)
