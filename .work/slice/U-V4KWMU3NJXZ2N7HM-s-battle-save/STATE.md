---
phase: finalize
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
In: world save v5 (orders, commanders, players' avatars and falls); the room's part (AI reserves, outcome, starts, inputs, the judge); the seats' keys; the host's --save (every `save_every_s` of its hosting, on any orderly exit and on SIGINT/SIGTERM), --resume and --accept-edited-content; the dev loop restoring onto edited numbers
Out: the snapshot host's transport books (a client is fresh on rejoin)

## Context & constraints
The world save stays the world's and the room's state is its own part, so each module serializes the state it keeps private. A save holds only what the next tick reads before a phase writes it (L-WOHG5J7H6X2YY4HE): `at_avatars`, which resolve writes and the judge reads in the same tick, is left out, and so is `Formation.seat`, which the scenario fixes.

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
Verify the review round's fixes, then merge.

## Evidence
All on gpc21 (16 cores, load average about 5), a loaded shared host: the numbers are for size and I/O, not sim budgets.
- Per-tick digest: `mise run save:resume` saves the 5,040-agent co-op battle at tick 2415 (8 formations marching on orders, 2 blows in the judge's hands, 8 guards raised, one avatar fallen with its take-over under way, 2 AI reserves committed), plays 300 ticks on from the save beside the uninterrupted run, and fails unless every tick's digest (world digest plus every formation's order and every player) matches and the saves at tick 2715 are the same 1,964,136 bytes. It passes at 1 thread and at 4. The bots steer, order, guard and strike through the host's own room.
- Headless server: `server --hosting coop --save F`, ended after 8 s with a client connected (its march of formation 0 given and acknowledged), saved tick 197: "orders in force: formation 0 marches to (127.9, 40.1), now at (135.8, 36.5)". `server --resume F`: "resumed from F at tick 197, 1 of 8 seats keep their players' keys, orders in force: formation 0 marches to (127.9, 40.1) ...", then the client rejoining with the same key file: "host: seat 0 taken again by its key from 127.0.0.1:58726", and the host ticks on from 197 (to 334).
- Refusal: the same save under a content copy with one damage figure edited: "error: the save was made under other content (digest 0xfc7442889cb3cb0d, the content now is 0xa18cb8cf812715e9); a host goes on from it only if its operator agrees", exit 1; with `--accept-edited-content` the host resumes. The flag without `--resume` is refused.
- Dev loop: `dev-battle --ticks 100` saved under content A; `dev-battle --restore` under an edited copy continued to tick 200 (digest changed 0x666999da702dab92 to 0x69bfa4e915a19fbb).
- Size and time for the 5,040-agent co-op battle: 1,964,132 bytes (about 390 bytes an agent), written in 2.4 to 3.3 ms and read in 2.8 to 2.9 ms.
- `mise run check`: 28 tests pass, static checks pass.

Review round (same host):
- A kill loses little: `save_every_s` (1 to 86400, in the hosting record, which the content digest leaves out, so tuning it never refuses a save) sets how often the host writes its save; the write goes to `PATH.partial` and is renamed. With the interval at 1 s and the server killed with SIGKILL while a client played, the log shows saves at ticks 18, 49 and 79, and a second server resumed from the tick 79 save.
- SIGINT and SIGTERM: `server/signals.pmr` over `server/c/signals.c` sets a flag the main loop looks at; the host then saves and goes down ("asked to end by a signal", "host: saved tick 17 ..."). `mise run smoke` now ends a server with `kill -TERM`.
- The final save runs however `play` ends, the socket error included (`run` saves, then returns the error). A save that cannot be written is said and returned: server run with `--save` into a folder that does not exist: "host: could not save tick 0 to …: WriteFailed(path = …x.save.partial)", exit 1. The periodic save says so and tries again at its next time. The socket-error path itself I could not provoke; it is the same code path as any `play` error.
- Absent players follow the live rule: a resumed seat that holds a key and has no peer is `awaited`; from the first player's join the host counts `seat_silence_ms`, then hands the seat's formations to the AI ("host: seat 0's player has not come back in 3s, the AI commands it", seen with a second client joining a resumed coop host). The key is kept, so the player gets the seat back and the formations as they stand.
- `mise run smoke` runs `dev/smoke-resume.sh`: a client plays on a server that is ended by SIGTERM, a second server resumes the save, and the same key file gets "taken again by its key". It covers Run.open's resume, the clock and the re-seating. It waits with bounded polls of its own (CI has no `waitfor`), takes its ports from the system (`--port 0`, read from the server's log) so checkouts running it at once never meet, ends each process with its process group (the client is xvfb-run's child), checks both servers' exit codes and that the save exists. It passes with `~/.local/bin` out of PATH.
- Test: `test_a_save_that_does_not_fit_is_refused_with_its_reason` (version, kind, digest, and the dev loop's edited-content way). D-D4FZG3W2Q7WUFBOS names save and restore among the few things that must not break silently, so I judged the header's refusals covered.
- A deeper history under edited content: `History.first` is the earliest tick recorded, so `oldest()` never reaches ticks a save did not hold and a judged blow clamps to the first. A save at history 64 resumed under content with 96.
- Layers: `core/bytes.pmr` is a leaf the sim imports; the header (`Kind`, `Under`, `LoadError`, version) is `core/save/header.pmr`, which the world's and the host's saves both use. One `bytes::NUMBER_MOST`; `CEILING`, `corrupt` and `other` are private; the bare 12 is `SAVED_BYTES_PER_AGENT`; `seating::keys_held`. `ai::committed_count` and `fight::in_flight` are not bench-only any more: the resume log says how many reserves were committed and blows were in the judge's hands, which is what an operator asks of a resume, and the bench prints the same.
- The reloader's digest moves only when every changed document applied live: a document that waits for a restart leaves the world on what it started with.
- `mise run check`, `smoke`, `save:resume` (1 and 4 threads, 300 of 300 and the same 1,964,136 bytes), `net:hash` (1 and 4 agree) and `dp check` pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- B-Q73MKXEKZ36CDZQ6 and B-SC6LYDIAIAVD5UTK are done by this slice.
- [x] backlog: whether a resumed seat whose player does not return is held by the AI after `seat_silence_ms` (as now, the live rule) or stays frozen under the player's last orders is the owner's policy; a setting for it belongs beside B-T6DO2KRXIZWN4KRW.
- [x] backlog (low): after a resume, a joiner with no key can take a keyed seat whose player has not yet returned, once no unkeyed seat is free; the key then holds it no longer.
- [x] backlog: a save is renamed into place without an fsync of the file first, so a power cut can leave a renamed save with missing data.
- [x] backlog: on Windows the server catches Ctrl+C but not a console close or Ctrl+Break, so it does not save on those.
- [x] backlog: the dev loop's digest after a reload that mixes live and restart documents describes neither the old content nor the new.
- [x] backlog: the hosting's seat map is not in the content digest, so a save resumes under another seat map unless the seat count differs.
- [x] learning (friction, language): std cannot catch a signal; a 20-line C file through `#c_source` and `#link` did it (`server/c/signals.c`), so pomar's FFI is enough for SIGINT and SIGTERM.
- [x] learning (correctness, our design): a content digest that covers every setting makes an operator-only setting (how often a host saves) refuse the saves it tunes; such settings belong in the hosting record, which the digest leaves out.
- [x] learning (correctness, our design): the snapshot host's dead-agent rest positions are transport state a save leaves out, so the resumed room re-seeds them from the world; and the host's tick clock must start at the saved tick, or a resumed host never ticks.
- [x] learning (friction, language): a block taking a `*mut` parameter must be written `{ mut w => f(mut w) }`; `{ w => f(w) }` fails as read-only.
- [x] learning (correctness, our design): comparing the final save byte for byte, as `save:resume` does, is stronger than the per-tick digest, which skips the fallen (L-OPS23E2ZTBODPR3Z) and sees no formation or player state.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 smoke-resume without waitfor
- 2026-12-20 review round: periodic and signal saves, awaited seats, resume smoke, layering fixes
- 2026-12-20 save v5 and the host's part, the host's --save/--resume flags, and save:resume with the evidence above
- 2026-12-20 phase execute → finalize
