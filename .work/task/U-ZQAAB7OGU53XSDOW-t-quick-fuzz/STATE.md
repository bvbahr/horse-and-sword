---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - claude
created: 2026-12-20
success_criteria:
  - The fuzz test still feeds the host random, truncated and corrupt datagrams of every kind it hears, and passes within a small share of the 10 s timeout, timed with the host's load average stated
  - mise run check passes
---

# task/t-quick-fuzz

## Purpose
The pre-commit check passes on a loaded host: the host fuzz test (core/net/room_test.pmr test_no_bytes_make_the_host_panic) takes 6.5 s of its 10 s timeout on an idle host and fails under load

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Where the time went: the room's tick (`advance` → `session::run` over the 5000-agent crush), run after every decoded command. Without the tick the 20,000 rounds take 0.1 s; `Room.open`, snapshots (never taken) and the debug build are not the cost.
- The test opens the room on a tiny scenario (`core/net/testdata/`: 4 agents a group, 16 in all, the shipped units, tuning, formations and melee linked in) and ticks after every decoded command, so every decoded steer still reaches the sim. Joins are not heard by the room: their fuzz is `handshake_test`'s. `Hosting.load` takes its scenario folder as an argument, so no code changed.
- `pomar test core/net/room_test.pmr --run host_panic`: before 6.0 s at load average 16.9 (6.5 s idle); after 0.127 s at load average 9.0. (An earlier commit ticking once per 400 rounds took 0.35 s, and was replaced because it starved the sim of steers.)

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 host fuzz ticks a tiny room after every decoded command
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 phase execute → finalize
