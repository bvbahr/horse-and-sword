---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - With no soldier of the seat standing, the prompt does not say one is coming or can be taken
  - After a rejoin the seconds the prompt counts are those the host still waits
  - Once the battle is decided the prompt promises no soldier
---

# task/true-fall-prompt

## Purpose
The line a player reads after their soldier falls says what will come true, so that nobody in the playtest waits for a soldier who never comes.

## Scope
In: the host's word on when a soldier can be taken and whether one is left, in the snapshot; the prompt's lines for each state.
Out: which soldier is taken, the delay, the key, what happens once the battle is decided (B-JZTYCLLROZAABBKC).

## Context & constraints
Promoted from B-KBSYFEC2L6W2KL2I and B-VW67NDPE27JI535J, from the reviews of the fall prompt and of the free camera. The host takes a soldier only while one of the seat's foot soldiers stands (`relieve` in core/battle/sim.pmr) and looks again each tick; the client counts the delay by its own clock and does not know whether any stands. After a rejoin it counts from 0.

The simulation's hash stays; the handshake rises, and so it does on bearer-rules: whichever merges second takes the next number.

## Next
Reviewed at d964b84: nothing in the code holds the merge. The author mends the small findings (a damaged alive byte, the words for none left, a test for the outcome told again at a join). What the line says once the battle is decided is asked on drive-calls/2026-12-25e-after-the-battle (decided-line): the host still gives a soldier then, so the third criterion, written before that was seen, goes with the owner's answer. On offer: flying_decided, falling_decided and the decided argument go away. Then the merge. The handshake is 19 here and on bearer-rules: whichever merges second takes 20.

## Evidence
- 2026-12-25, d964b84, by its author, not yet reviewed: the host's seconds and whether a soldier is left ride in the snapshot's header, at most 1 byte more a snapshot; over loopback the line goes on from the host's count after a rejoin (23 s before leaving, 20 s after, of 40); with none left and once the battle is decided it promises no soldier. check, net:hash (main's hash), save:resume, smoke and bench:net pass; five breaks on purpose each made a test fail. Pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/fall-prompt/show.
- 2026-12-25, independent review of d964b84: who can be taken is one rule for the host's word and the take-over; the word costs 5.7 us for all 8 seats at 5,040 agents; the first snapshot after a resume from a save tells the wait as it was before; stray flags, too long a wait and a header cut short are refused. Medium, the owner's: once the battle is decided the lines hide that F3 still gives a soldier.

## Harvest
- [ ] decision: a fallen player's wait and whether a soldier is left ride in the snapshot's header; the client counts no clock of its own
- [ ] backlog: the net bench's scenario eight reads order p99 251 ms against 250 on main and still exits 0
