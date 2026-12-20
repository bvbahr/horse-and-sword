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
In: world save v5 (orders, commanders, players' avatars and falls); the room's part (AI reserves, outcome, starts, inputs, the judge); the seats' keys; the host's --save, --resume and --accept-edited-content; the dev loop restoring onto edited numbers
Out: the snapshot host's transport books (a client is fresh on rejoin); what the AI does for a player who never returns (Harvest)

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
Review, then merge.

## Evidence
All on gpc21 (16 cores, load average about 5), a loaded shared host: the numbers are for size and I/O, not sim budgets.
- Per-tick digest: `mise run save:resume` saves the 5,040-agent co-op battle at tick 2415 (8 formations marching on orders, 2 blows in the judge's hands, 8 guards raised, one avatar fallen with its take-over under way, 2 AI reserves committed), plays 300 ticks on from the save beside the uninterrupted run, and fails unless every tick's digest (world digest plus every formation's order and every player) matches and the saves at tick 2715 are the same 1,964,136 bytes. It passes at 1 thread and at 4. The bots steer, order, guard and strike through the host's own room.
- Headless server: `server --hosting coop --save F`, ended after 8 s with a client connected (its march of formation 0 given and acknowledged), saved tick 197: "orders in force: formation 0 marches to (127.9, 40.1), now at (135.8, 36.5)". `server --resume F`: "resumed from F at tick 197, 1 of 8 seats keep their players' keys, orders in force: formation 0 marches to (127.9, 40.1) ...", then the client rejoining with the same key file: "host: seat 0 taken again by its key from 127.0.0.1:58726", and the host ticks on from 197 (to 334).
- Refusal: the same save under a content copy with one damage figure edited: "error: the save was made under other content (digest 0xfc7442889cb3cb0d, the content now is 0xa18cb8cf812715e9); a host goes on from it only if its operator agrees", exit 1; with `--accept-edited-content` the host resumes. The flag without `--resume` is refused.
- Dev loop: `dev-battle --ticks 100` saved under content A; `dev-battle --restore` under an edited copy continued to tick 200 (digest changed 0x666999da702dab92 to 0x69bfa4e915a19fbb).
- Size and time for the 5,040-agent co-op battle: 1,964,132 bytes (about 390 bytes an agent), written in 2.4 to 3.3 ms and read in 2.8 to 2.9 ms.
- `mise run check`: 27 tests pass, static checks pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- B-Q73MKXEKZ36CDZQ6 and B-SC6LYDIAIAVD5UTK are done by this slice.
- [ ] decision: a resumed host keeps a seat's formations under the saved player's last orders while that player has not returned (the avatars halt); the AI takes a seat only after it was occupied and fell silent, so a player who never returns leaves their formations frozen. Owner call; relates to B-T6DO2KRXIZWN4KRW.
- [ ] learning (correctness, our design): the snapshot host's dead-agent rest positions are transport state a save leaves out, so the resumed room re-seeds them from the world; and the host's tick clock must start at the saved tick, or a resumed host never ticks.
- [ ] learning (friction, language): a block taking a `*mut` parameter must be written `{ mut w => f(mut w) }`; `{ w => f(w) }` fails as read-only.
- [ ] learning (correctness, our design): comparing the final save byte for byte, as `save:resume` does, is stronger than the per-tick digest, which skips the fallen (L-OPS23E2ZTBODPR3Z) and sees no formation or player state.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 save v5 and the host's part, the host's --save/--resume flags, and save:resume with the evidence above
