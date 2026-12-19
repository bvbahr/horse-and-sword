---
phase: finalize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 'The per-tick work of an agent is defined and reported: formation steering, separation, targeting and melee resolution'
  - Agents are kinematic and are not Box3D bodies
  - 5,000 agents run headless at 30 Hz within 8 ms p99 on deb19, reported at 1 thread and at 4 threads
  - Whether the sim needs a job system is answered, given that pomar workers cannot create arenas of their own
  - The report separates language-caused cost from design cost, naming any hot loop moved to C
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-battle-sim

## Purpose
Measure whether 5,000 agents in formations on a flat field can be simulated headless at a 30 Hz tick. This is the sim half of the scale gate, and the sim the integration wave builds on.

## Scope
In: A headless sim of agents in formations on a flat field, with its bench.
Out: Rendering, networking, siege navigation and real combat balance.

## Context & constraints
mork's horde measurement was voxel navigation and says little about formations on a field, so this spike measures the real thing. deb19 has four threads, so the threading result is what decides the gate.

## Next
Review, then the integration wave builds on `core/battle`.

## Evidence
Per-tick work of an agent (`core/battle/sim.pmr`, `steer`): hold its formation slot with the formation's own velocity as feed-forward; keep or look for an enemy target (3x3-and-beyond grid scan every `retarget_ticks`, dropped beyond `drop_range`); close on it, or stand and strike when in `reach` and off cooldown; get pushed out of overlapping bodies (3x3 grid); limit acceleration and speed; integrate into a back buffer. Formations march and turn (`march`), blows land in index order (`resolve`). Agents are SoA f32 points; no Box3D bodies.

deb19 (i5-7500, 4 cores, load 0.07 before the runs and 0.69 after), `bench-battle --release`, 5,000 agents at 30 Hz, 3 runs each, gate 8 ms p99 (`mise run bench:battle`). The gate is judged on `crush`: 5,000 agents in 13 ranks of 100 a formation, 0.6 m apart, the two sides 4 m apart at the start, so all of them seek, chase, press on each other or strike; 600 ticks, which is the whole dense fight (1,786 agents are left at the end, and the fight is over by about tick 1,000). `bench` is the march-and-clash case: three 20-rank lines a side, 90 m of marching, only the front ranks engage; 3,600 ticks.

| scenario | threads | tick p50 (ms) | tick p99 (ms) | worst (ms) |
|---|---|---|---|---|
| crush (the gate) | 1 | 2.16 to 2.18 | 3.71 to 3.80 | 3.8 to 3.9 |
| crush (the gate) | 4 | 0.68 to 0.86 | 1.08 to 1.46 | 1.2 to 2.0 |
| bench | 1 | 0.95 | 1.31 to 1.34 | 1.4 |
| bench | 4 | 0.43 to 0.44 | 0.57 to 0.62 | 0.9 to 5.4 |

Both thread counts are inside the gate: the margin on crush is 2.1x at 1 thread (3.8 ms p99) and 5.5x at 4 threads. Phases on crush at 1 thread, p50: steer 2.08 ms, grid 0.07 ms; at 4 threads steer is 0.76 ms (2.7x). The same binary gives the same state digest at 1 and 4 threads on deb19, and on gpc21 (i7-11700KF) against deb19, both glibc 2.41, compared at the end of runs of 300, 600 and 900 ticks of crush and 3,600 ticks of bench (e.g. crush 600: 0xbc172a22a9f0be45, bench 3600: 0xe257a656a7e0fec6). That shows end states agree, not every tick; Windows is untested. gpc21 is loaded and its timings provisional.

Job system: not needed. A worker cannot create an arena, but the steer phase allocates nothing: every array is laid out at setup, each agent iteration writes only its own entries, and pieces of 64 agents are taken off one atomic cursor. The whole scheduler is `core/battle/runner.pmr`: persistent workers woken by a one-slot channel each, and a WaitGroup of pieces the caller waits on, so a worker that wakes late does not hold the tick. A job system would be needed only for tasks that allocate or differ in kind (path queries, siege navigation), and then each worker is handed its own arena at setup.

Language against design, deb19, 1 thread, p99 (ms), crush / bench:
- Language: `--release` against `--release --unchecked` (bounds, overflow, divide and conversion checks off) is 3.69 / 1.31 against 3.32 / 1.15, so the checks cost 10 to 13 percent. The generated C (`--emit-c`) is plain scalar C: each index is a compare and a panic branch, `/` and `%` carry zero and -1 guards, array headers are reloaded through the world pointer. No hot loop was moved to C: the gate is met with room and the language cost is that small.
- Design (content, so moddable): `cell_size` 2 m, as shipped, scans about 25 candidates per agent for separation where about 1 in 100 touches (counted on `bench`, 1,000 ticks, gpc21: 127,000 separation and 101,000 target candidates a tick, about 3 ns of steer time a candidate). 1.4 m (the validated minimum) gives 3.28 / 1.41, 4 m gives 6.40 / 2.20. `retarget_ticks` 1 gives 4.41 / 3.38, 32 gives 3.07 / 1.19. Idle agents scanning for targets across 81 cells is most of the bench scenario's cost before contact.
- Debug builds take about 2 to 3 times as long.

Bad content is refused at load with the key at fault (checked by hand: unknown key, missing key, bad unit name, duplicate id, negative radius, cell_size under two radii, drop_range under acquire_range, a reach under the two radii, a formation whose corner is off the field).

`mise run check` passes. Commits: content loader, sim and bench.

## Harvest
- [x] learning: performance, language. pomar `--release` keeps bounds, overflow, divide and conversion checks, which cost 10 to 13 percent of a tick of this scalar sim code against `--unchecked` on deb19; the C it generates is plain scalar (vectorisation not inspected), about 3 ns of steer time per grid candidate.
- [x] learning: performance, our design. The grid's `cell_size` and `retarget_ticks`, both content, move the tick more than the language does: 4 m cells take the crush from 3.7 to 6.4 ms p99 at 1 thread and retargeting every tick to 4.4 ms. Content validation only guards the lower bound; the crush bench guards the rest.
- [x] learning: performance, language and library. Fork-join over `std/thread` (persistent workers, a one-slot `Channel` each to wake them, a `WaitGroup` of pieces to join, an `AtomicInt` cursor over 64-agent pieces) needs no job system and gives 2.6x to 3.4x at 4 threads on the crush; the serial grid build bounds it. Ticks of 5 to 7 ms seen at 4 threads on a few runs are most likely OS scheduling (a channel wait is a futex wait); our first runner also waited for every worker to wake, which made such a delay the tick's, and now waits for pieces instead (our design).
- [x] learning: correctness, language and library. The same binary gives bit-equal end state at 1 and 4 threads, and on an i7-11700KF and an i5-7500 with glibc 2.41 at 300, 600, 900 and 3,600 ticks, with f32 sin, cos and atan2 from libm in the formation step. Windows (MSVC) and a different glibc are untested and are what a replay or lockstep would have to prove before trusting it.
- [x] learning: friction, language. Threads: a worker takes `mut worker: Worker` to read `*mut` pointers out of its argument, `let own` is needed for an Array of Threads, and a pointer to the caller's local world is accepted at spawn; each took one compile round. Imports without a leading dot resolve from the project root, so `import "content"` inside `core/battle` found the root `content/` folder and had to be `"./content"`.
- [x] learning: friction, language. std/json gives a parsed tree and no schema, so strict loading (every key asked for, unknown keys refused, ranges, names) is ours: `core/content/reader.pmr`, about 170 lines, shaped after darg-pomar's.
- [x] decision: the sim runs on f32 SoA arrays with a double-buffered position and velocity, serial march, grid and resolve phases and a parallel steer phase, so outcomes do not depend on the thread count.
- [x] decision: the sim reads no clock; benches time phases through a block `tick` calls after each phase.
- [x] backlog: a cheaper idle target search (skip it while no enemy formation is within acquire range plus formation extent), and a parallel or sparser grid build (32,000 cells zeroed and summed a tick on the gate field), if a richer sim eats the headroom.
- [x] backlog: a determinism check beyond the digest at the end: a per-tick digest compared between two runs, and a Windows run, before netcode relies on replay.
- [x] process: a gate scenario must keep most agents in contact for the whole run (the first `bench` flattered: marching and thin contact), and a fixed tick count must cover the dense part of the fight, not the empty end of it.

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 content loader, sim phases, fork-join runner and the bench written; first numbers on gpc21
- 2026-12-19 measured on deb19 at 1 and 4 threads; gate met
- 2026-12-19 review fixes: blows consumed each tick, gate judged on crush, runner waits for pieces, content checks for reach and formation extent; re-measured on deb19
- 2026-12-19 harvested into learnings, one decision and two backlog items; reviewer's low findings folded in
- 2026-12-19 phase execute → finalize
