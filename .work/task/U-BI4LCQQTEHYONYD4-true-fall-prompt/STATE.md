---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - With no soldier of the seat standing, the prompt does not say one is coming or can be taken
  - After a rejoin the seconds the prompt counts are those the host still waits
  - Once the battle is decided no fallen player is given a soldier, and the prompt promises none
---

# task/true-fall-prompt

## Purpose
The line a player reads after their soldier falls says what will come true, so that nobody in the playtest waits for a soldier who never comes.

## Scope
In: the host's word on when a soldier can be taken and whether one is left, in the snapshot; the prompt's lines for each state; no more soldiers once the battle is decided (the owner, 2026-12-25).
Out: which soldier is taken, the delay, the key; a new battle after the decided one, which the owner leaves as it is: whoever hosts ends the host, and everyone joins again.

## Context & constraints
Promoted from B-KBSYFEC2L6W2KL2I and B-VW67NDPE27JI535J, from the reviews of the fall prompt and of the free camera. The host takes a soldier only while one of the seat's foot soldiers stands (`relieve` in core/battle/sim.pmr) and looks again each tick; the client counts the delay by its own clock and does not know whether any stands. After a rejoin it counts from 0.

The simulation's hash stays; the handshake rises, and so it does on bearer-rules: whichever merges second takes the next number.

## Next
The author adds the owner's rule on fall-prompt (3ac627d, main in it, pushed): no soldier once the battle is decided. Then a look at that change and the merge, and bad-link-keeps-seat after it. The handshake is 19 here and on bearer-rules: whichever merges second takes 20.

## Evidence
- 2026-12-25, d964b84, by its author, not yet reviewed: the host's seconds and whether a soldier is left ride in the snapshot's header, at most 1 byte more a snapshot; over loopback the line goes on from the host's count after a rejoin (23 s before leaving, 20 s after, of 40); with none left and once the battle is decided it promises no soldier. check, net:hash (main's hash), save:resume, smoke and bench:net pass; five breaks on purpose each made a test fail. Pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/fall-prompt/show.
- 2026-12-25, independent review of d964b84: who can be taken is one rule for the host's word and the take-over; the word costs 5.7 us for all 8 seats at 5,040 agents; the first snapshot after a resume from a save tells the wait as it was before; stray flags, too long a wait and a header cut short are refused. Medium, the owner's: once the battle is decided the lines hide that F3 still gives a soldier.
- 2026-12-25, 496072d: a byte that says neither standing nor down and flags nobody defines are refused, and each check taken out fails test_a_wait_out_of_range_is_refused; with none left the line says that none of your foot soldiers is left, which fits at 800x600. check, net:hash (main's), save:resume and smoke pass.
- The owner on drive-calls/2026-12-25e-after-the-battle (2026-12-25): decided-line no-more, give no more soldiers once it is decided; next-battle as-now, leave it as it is.
- 2026-12-25, 8494fb0, with the first-person view of main in it: no one is given a soldier once the battle is decided, by the one rule that also tells the fallen player; whoever holds a standing soldier keeps him over a rejoin; the rule taken out fails three tests, the outcome not restored from a save fails one. Read by the lead: sound. The four lines after the decision were seen on screen with soldiers left and with none. check, net:hash (main's hashes), save:resume and smoke pass. Left: when the datagram that tells the decision is lost, a fallen player may read for a second that none of their soldiers is left.

## Harvest
- [x] decision: a fallen player's wait and whether a soldier is left ride in the snapshot's header (D-C46MZ6QWKA2QZESJ)
- [x] decision: once the battle is decided no one is given a soldier (D-ROX2CFNMAAB5ENHU)
- [x] backlog: the net bench's scenario eight reads order p99 251 ms against 250 on main and still exits 0; a note on B-223HJGXWLXZ5JV56
- [x] backlog: no test that a join has the outcome told again, nor of what the client hands the prompt (B-BYHBOGALTTMFFNSV)
