---
phase: finalize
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
In: an AI commander per side (doctrines in content/battle/ai.json, named per side in the scenario, reserves per group); the AI ordering through orders::apply under session::may_order, on a cadence; a formation's seat apart from its commander, so a seat's formations go to the AI while no player sits in it and back when one does; a seat silence timeout (net.json) and a leave message; the battle's outcome by a CEL rule (content/battle/outcome.json), decided by the host and shown on every client; net:hash failing when 1 and 4 threads part.
Out: an AI that steers avatars; ending or freezing the battle at the outcome (the battle runs on); a scoreboard or results screen beyond the banner and the title.

## Context & constraints
The AI is serial and reads only the world and its own state, so every machine decides alike (D-K3DMTQMUGWL5MFSR). Behaviour is content, logic is code. The melee slice (U-57PWOSZSND7VL2EG) claims message kind 6, so leave and outcome are 7 and 8, and the handshake version is 3.

### Origin
Promoted from backlog: B-KIWYQ4OHRSNCR76X Free a silent player's seat: a silence timeout and a leave message in Seating

### Why
Co-op needs an enemy that fights back and troops that keep fighting when a player is missing, and a battle needs an end the players see.

### Done-when
- a seat whose client has been silent for a time set in content is freed for the AI, and a leave frees it at once

### Notes
For M1 slice 7 (s-ai-side). `Seating` has no silence timeout, so a client that goes away holds its seat (`Place.peer`) until the host ends; `leave` would be a new message kind after KIND_REFUSE. The timeout is the real mechanism and leave only speeds it up (D-UMJTEI2HUZCMKOKL). Found in U-QTPFPC4R5OD27VSN.


## Next
Hooks from s-own-troops: the AI drives a formation through orders::apply and session::may_order with a commander of -1 for an AI formation; session::hold_commanded holds only seats' formations, so releasing an empty seat's formations means clearing held and handing them to the AI; Formation.commander is where an AI or a player takes a seat's formations over.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `mise run net:hash` (coop "eight", 4 of 8 seats empty, AI commanding east and the empty seats, avatars fall at 300): 1 and 4 threads agree at ticks 300/600/1200 (0xcacc34b53393dc6b, 0x9be70ce4d18c0c73, 0xe6a0b31f69325305), 8 take-overs; the task now exits 1 when they part.
- `mise run smoke`: the client's leave reaches the host ("host: seat 0 left, the AI commands it").
- Silent then back, binaries of 1cfbde0 (/scratch/agent2/horse-and-sword/U-A3R2HBEM74CYXXJN/silent_run.sh back3 3.8, logs back3_*.log): `server --hosting coop`, client `--join` on render_gate_command's script, SIGSTOP for 3.8 s at 10 s (longer than the 3 s seat silence, shorter than the client's 5 s): "seat 0 silent for 3s, the AI commands it", "seat 0 is back"; the client's orders at 20 s and 58 s come after: "the host acknowledged 3 of the 3 orders given", and the march's formation went from 62.1 m to 8.0 m of its flag. On closing: "seat 0 left". The first run's client died of its own 5 s silence timeout (a 4.5 s pause, during which the host sends a silent seat nothing), and was not scripted (played mode reads the keyboard), so it showed no order; with a 6 s pause (gone_*.log) the client gives up and its leave arrives ("seat 0 left").
- `room_test` test_a_player_back_from_silence_orders_on: fails on the old free_seat (restart_seat) with "the player's next order after coming back is not taken", passes now.
- Outcome: client on `ai_battle` (coop, 7 empty seats and the east to the AI): "host: side 0 beaten at tick 3392: side 1 wins", "client: at 112.9 s the battle is decided: your side lost"; the banner and the window title show it.
- `bench-battle --threads 1 --scenario coop --ticks 3600` on deb19 (i5-7500, load 0.18 to 0.38), the AI commanding both sides: tick p50 1.31 ms, p99 1.80 ms (again: 1.34, 1.78); the AI's turn p99 0.003 ms; within 8 ms. The coop bench measures another battle from this slice on: the AI holds, advances and commits by doctrine where every formation used to advance at once, so coop numbers from before are not comparable. The gate's trend (bench/results/gate.jsonl, benches in content/bench/benches.json) runs only crush, at 1 and 4 threads, whose scenario names no doctrine and plays as before; the march-and-clash runs only in `mise run bench:battle` and is not trended.
- Screenshots every 15 s of the `ai_battle` run: /scratch/agent2/horse-and-sword/U-A3R2HBEM74CYXXJN/shots/ (lines hold, then engage at 75 s; the lost banner at 120 s).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: an absent player's avatar stands idle while the AI commands their formations; the AI steers no avatar
- [x] backlog: the player has no engage order: Aim.Engage is the AI's alone and does not travel (the AI's orders never go over the wire, since every machine runs it); giving it to players needs a control and a wire kind
- [x] backlog: the battle runs on after the outcome; whether it freezes, ends the host or shows a results screen is the owner's call
- [x] backlog: the doctrines (ai.json), the reserves in coop and the beaten rule (60 % lost) are first numbers; balance is the owner's call at playtest
- [x] learning: message kind 6 is the melee slice's, so leave is 7 and outcome 8; both slices move handshake::VERSION, so their merge must settle on one number above both

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 AI commander, seat handover, silence and leave, outcome rule and its message, net:hash compare
- 2026-12-20 evidence: net:hash, silent-then-back, outcome on the client, deb19 bench, screenshots
- 2026-12-20 review fixes: a seat freed for silence keeps its order numbering (the returning player was locked out of ordering), one source of whether a seat is taken, the outcome said once a second and counted, engage off the wire
- 2026-12-20 phase execute → finalize
