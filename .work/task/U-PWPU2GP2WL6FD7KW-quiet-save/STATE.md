---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - On deb19 a periodic save of the crush, 5,000 soldiers, holds the host's thread for at most 2.5 ms at p99, so that the tick beside it stays within the sim gate's 8 ms
  - A resumed battle goes on as the one that was saved, by save:resume to the byte, and a battle that saves plays as one that does not
---

# task/quiet-save

## Purpose
Once a minute every player of a large battle feels it stand still while the host makes its save. At the playtest that would be taken for a fault of the fight.

## Scope
In: what the making of a save costs the host's thread.
Out: the small faults of the save's file under Notes, which go back to the backlog on closing.

## Context & constraints
- The bound was set on 2026-12-25 before any measuring: the sim gate allows 8 ms, the crush takes 5.41 at p99 on deb19 (gate.jsonl), and what is left is the save's.
- D-KLPWWUPW4RO6SENQ stands: one thread puts one save at a time on the disk, one that falls due meanwhile is skipped and said, and the last save of a run is waited for.
- The branches of the weapons' lengths, the slashes and the dropped link wait on the owner and change what a battle holds, so the change here must not make their merges harder than it has to.

### Origin
Promoted from backlog: B-2EIQNPIDNWEZCQON Making a large battle's save holds the host for most of a tick

### Why
Once a minute a large battle stands still while its save is made: turning the battle into bytes takes a median of 8.5 to 24 ms and up to 110 ms on a busy host, most of a tick or several of them, for every player at once. Putting the bytes on the disk no longer adds to it (U-5SPO34SGB3JLCZ5N).

### Done-when
- A periodic save of the largest battle never holds the host's thread for more than a part of a tick agreed before measuring

### Notes
What the reviews of U-5SPO34SGB3JLCZ5N left, each small:
- Two hosts given the same `--save` share one `.partial`, and one could rename the other's half-written file into place: a lock beside it, as the client's key has.
- The client's key and options are written without being synced, and losing the key loses the seat.
- The save holds the seats' keys and is readable by everyone on the machine, where the client's key file is private.
- A write that failed leaves its `.partial`, and says only which file, not that the disk is full or the folder closed.
- On a Mac `fsync` does not empty the drive's cache.


## Next
Closing: merged, harvested.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Where the time goes, by the coder on a quiet deb19 (2026-12-25, main e1c197f, 499 saves of the crush in a bench of its own): p50 5.52, p99 5.70, worst 5.88 ms; 4.4 of it is the room's part, nearly all the judge's 37 ticks of history, 3 of the save's 3.5 MB; the world 0.9. The first save is no slower than the others, so new memory is not the cause; bytes put one at a time look like it, not shown yet. Reserving each column and filling it with std's puts won nothing.
- quiet-save c399a57 (pushed, 2026-12-25), by its author, in review: whole columns are copied as memory holds them, in core/bytes.pmr alone. A real server on deb19 that saves the crush every second to disk, one client over the network, held its thread for 1.0 ms at p50, 1.1 at p99 and 1.2 at worst over 211 saves (5.5, 5.7, 5.8 over 122 before); encoding alone 1.065, 1.241, 1.298 (5.505, 5.816, 6.187). No save skipped, no tick late. Same bytes over 500 saves, a battle with 500 saves ends in the same save as one with none, save:resume 300 of 300 ticks, check, net:hash and smoke pass. Neither the kept buffer nor the writer's thread was needed. Logs: gpc21:/scratch/agent1/horse-and-sword/scratch/quiet-save/.
- The independent review (2026-12-25, fable): merge, nothing above low. The copy is right for every case a caller can reach, the bytes are the same for 0 to 5,000 values with the extremes, and a value past 32 bits still stops; three planted breaks fail the check; memory, capacity and allocations as before; the author's figures recounted from the server's logs. Low, taken in: the comment names the one thing the copy asks of a type. The claim that a battle that saves plays as one that does not was the author's word without a log; save:resume holds it, since its uninterrupted run saves on the way too, and what a save is made from is only read. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/quiet-save/review/.
- With main in, 0d8a42b (2026-12-26): check, net:hash 0x62f4b749f8746e51 as main's, save:resume 300 of 300 ticks in all four, smoke, all pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: std's appends and Array.extend go element by element, about 1.5 ns a byte, so a large column is copied whole (L-5PMTGE6Y7WZOUQ7W)
- [x] learning: 37 ticks of the judge's history are 3 of a save's 3.5 MB; about 17 should do by reading, and save:resume would not notice a history that is too short (L-JB4ETLTB2TZG373Q)
- [x] backlog: the server prints how long its saves held it, p50, p99 and worst, in its closing lines, so a gate can read it (B-MBNJ5NUIOZLAVBGD)
- [x] backlog: the five small notes on the files a host and a client keep (B-CHUE55TFR25E3Y2Z)
