---
phase: execute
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
Paused by the lead on 2026-12-25 for the owner's answer on the slashes, since two workers is the limit; goes on when a place is free (worktree quiet-save, no commits yet). Next in it: whole columns copied where memory and file have the same layout, one buffer kept between saves; if that misses 2.5 ms, the writer's thread makes the bytes from a copy. Then one review, main in, save:resume, net:hash and smoke, and the merge. On closing, the five small notes go back to the backlog.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Where the time goes, by the coder on a quiet deb19 (2026-12-25, main e1c197f, 499 saves of the crush in a bench of its own): p50 5.52, p99 5.70, worst 5.88 ms; 4.4 of it is the room's part, nearly all the judge's 37 ticks of history, 3 of the save's 3.5 MB; the world 0.9. The first save is no slower than the others, so new memory is not the cause; bytes put one at a time look like it, not shown yet. Reserving each column and filling it with std's puts won nothing.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
