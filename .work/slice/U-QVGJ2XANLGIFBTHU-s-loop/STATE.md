---
phase: finalize
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - In a named debug build mode, on a named host, the 5,000-agent battle state is snapshotted, the program rebuilt and the state restored in under 1 s, with release builds excluded
  - The save is a binary format that carries a version, and a save with a mismatched version fails at load with a reason
  - Content hot reloads without a restart
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-loop

## Purpose
Prove a state-preserving restart, which gives most of the benefit of code hot reload at low risk and also proves the save format.

## Scope
In: Snapshot and restore of the battle sim, a versioned binary save and content reload.
Out: Code hot reload by dlopen, and save migration.

## Context & constraints
A release build takes 1.3 to 2.4 s in pomar, so the one-second bar applies to debug builds. std/json costs about 84 bytes of arena per byte, so the save is binary. Saves and content must move forward (see PILLARS.md).

## Next
Built and measured; awaiting review and integration.

## Evidence
Host gpc21 (this development host; 16 cores, shared, load average 0.3 during the runs), pomar 0.1.2, `pomar build` in its default debug mode (checks and stack traces on, no `--release`, no `--unchecked`), the 5,000-agent `bench` scenario. `mise run bench:loop` runs five restart cycles, each after a real edit of the program's source:

| cycle | save (request to exit) | build | start (launch to ready) | of which restore | total |
|---|---|---|---|---|---|
| 1 | 63 ms | 44 ms | 13 ms | 0.5 ms | 124 ms |
| 2 | 41 ms | 51 ms | 16 ms | 0.5 ms | 113 ms |
| 3 | 64 ms | 33 ms | 15 ms | 0.5 ms | 117 ms |
| 4 | 68 ms | 72 ms | 16 ms | 0.5 ms | 162 ms |
| 5 | 64 ms | 62 ms | 14 ms | 0.5 ms | 147 ms |

The bench edits a copy of the sources under the build folder, never the checkout. Earlier runs of the same five cycles gave totals of 109 to 156 ms. So the restart is about 0.14 s against the 1 s bar, with the build under half of it. A release build of the same program takes 1.24 s (three runs), so it is excluded, as the criterion says.
- The save's 40 to 70 ms is the wait for the running program to reach its next tick and see the request (a tick is 33 ms at 30 Hz, and pomar has no signals, so the request is a file polled once per tick); the write itself is 0.6 to 3 ms for about 140 KB.
- Restore (read, check, fill the arrays, recount) is 0.5 to 1 ms; reading content and spawning is 1.1 ms; the rest of "start" is the process starting and the driver noticing the line.
- Exactness: a battle run 600 ticks straight and one run 300 ticks, saved, restored and run 300 more write byte-identical saves, in the `bench` and in the `crush` scenario (`cmp` of the two `battle.save` files; digests equal).
- Refused saves, each with its reason at load and exit 1: another version ("the save is format version 1 and this build reads version 2"), cut short ("the save ends early, while reading x"), wrong tag, a NaN in x, a save of the `bench` scenario restored into `crush` ("it has 6 formations and this scenario has 4"), and the same totals with agents moved between formations ("formation 0 is 1000 spearman of side 0 and this scenario's is 1100 spearman of side 0"). Units are compared by id: `units.json` reordered restores fine, as it should, and a unit replaced is refused.
- Hot reload (a paced run, content copied under the scratch folder): a bad `units.json` is refused with the file and the reason and the old content stays; a `tuning.cell_size` change is refused as needing a restart; `units.json` with damage 99 applied at once (alive at tick 60: 4,366, against 4,899 without the edit); a `health` edit in `units.json` is refused as needing a restart; a valid `formations.json` change is reported as taking effect at the next restart.
- `loop run` survives a compile error: it reports it and waits for the next `loop:restart`, then builds and restores (tried with a broken `main.pmr`).
- `mise run check` passes, shellcheck (pinned, 0.11.0) over the repo's `*.sh` included.

## What the save holds, and what content reloads
In the save (format version 2, about 140 KB for 5,000 agents, little endian): tag, version, tick, agent and formation counts; per formation its side, unit id, agent count, x, y and heading; per agent x, y, vel_x, vel_y, health, target and cooldown. It is rebuilt on restore from the content, never saved: units, tuning and shapes; each agent's side, kind, formation and slot (the spawn sets them); a formation's facing vector (from its heading) and march velocity (the march phase sets it before steer reads it); head counts (from health); the grid, the blow and the double buffers (the tick fills them before it reads them). A save therefore moves onto edited content: edit the unit numbers and restore, and the same battle goes on with them. A save of different armies (other sides, units by id, or agents per formation) is refused.

Live reload applies `tuning.json` (all but `tick_hz` and `cell_size`) and the numbers of `units.json` (not which units there are). A unit's `health` is only what an agent is given at spawn, so editing it would reach no agent on the field: it is refused as needing a restart rather than applied in part, which keeps "applied" true for every value of an applied file (the alternative, saying which values do not reach agents, leaves a half-applied file the developer has to remember). It needs a restart: `health`, `cell_size` (it sizes the grid), `tick_hz` (tick lengths are counted in ticks), the list of units (agents hold indexes), and `formations.json` and the scenario (they only lay agents out at spawn). Every reload still reads and checks all of the content, so a bad scenario file is refused too.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: performance, language/toolchain: pomar's default debug build of a 9,700 line program (35 modules) takes 40 to 70 ms (the compiler's own object, no C compiler) and a release build 1.24 s, so a state-preserving restart is 0.14 s in all and the build is under half of it; the one-second bar holds with room, and code hot reload by dlopen has little left to buy.
- [x] learning: friction, library: std has no signal handling (see L-23CA2RHMCKIAM2L7), so the restart is asked for through a file polled once per tick, which costs up to a tick of latency (33 ms at 30 Hz) and is not tied to a platform (the driver, `dev/loop.sh`, is bash, so Windows would need its own); a signal would need FFI.
- [x] learning: friction, language: `println` is buffered when stdout is a file, with no flush in std, so a program whose output another process waits on has to write to `eprintln` (stderr is not buffered).
- [x] learning: friction, library: std/json's `BadJson` error does not name the document, unlike our `Invalid`, so a reload names the changed files beside the reason.
- [x] learning: friction, language: the lint refuses one letter parameter names and the checker refuses `mut` on an argument that is a pointer already, each costing a compile round when writing a new module; `bin::append_*` appends byte by byte, which costs nothing measurable at 140 KB (the save is 0.6 ms in debug).
- [x] learning: correctness, our design: a save needs only the state the next tick reads before any phase writes it; everything else is derived at restore, and the proof is byte-identical saves from a straight run and a restarted one. A new phase that carries state across ticks (a field written late and read early) silently breaks this, so the digest comparison is worth keeping as a bench when the sim grows (a check for s-bench-runner or the decision on tests D-D4FZG3W2Q7WUFBOS).
- [x] decision: a save binds to the content it is restored into only by counts and by each formation's side and unit kind; whether a save should carry a content digest, so that edited unit numbers are refused instead of moved onto, is the owner's call (a dev loop wants to move onto them, a host session with save and resume may not).
- [x] backlog: migration. Format version 1 is read by exact match. Moving a save forward needs a step per pair of versions from the version before the first save is shared, and the content that changes under a save (units added or removed, so kind indexes shift) needs ids in the save instead of indexes. Content moves forward the same way: a mod that renames a unit breaks a save that names it by index.
- [x] backlog: the save of the whole game (campaign, parties, the host's session) is out of this slice; `core/save/bytes.pmr` is the shared part (versioned tag, checked reads, finite floats, refusals with reasons) for the rest to build on.
- [x] backlog: the dev loop's program has no window; wiring the client to restore a save and to apply a reload is the next step when the client has a battle to show (s-battle-render).

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-loop → slice/s-loop (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 built the save, the content watcher, the dev run and the loop driver; measured on gpc21
- 2026-12-19 review fixes: the save names unit ids and per-formation agent counts (version 2); a health edit is refused; shellcheck pinned and in check; build errors do not end the loop; the bench edits a copy; the restart exit code has one source (a flag)
- 2026-12-19 phase execute → finalize
