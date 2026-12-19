---
phase: execute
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

deb19 (i5-7500, 4 cores, load 0.11 before the runs and 0.86 after), `bench-battle --release`, 3,600 ticks (two minutes of battle) per run, 3 runs each, 5,000 agents at 30 Hz, gate 8 ms p99 (`mise run bench:battle`):

| scenario | threads | tick p50 (ms) | tick p99 (ms) | worst |
|---|---|---|---|---|
| bench (3 formations a side, 1 m spacing) | 1 | 0.97 | 1.35 to 1.38 | 1.4 to 5.8 |
| bench | 4 | 0.44 to 0.45 | 0.59 to 0.64 | 0.8 to 4.5 |
| crush (0.5 m spacing, the packed worst case) | 1 | 0.97 | 3.84 to 3.85 | 4.0 to 4.1 |
| crush | 4 | 0.32 to 0.46 | 1.11 to 1.95 | 1.7 to 6.8 |

Both thread counts are inside the gate, by 5.9x on the gate scenario and 2x on the crush at 1 thread. Phases at 1 thread, bench p50: grid 0.13 ms, steer 0.83 ms, march and resolve under 0.02 ms; the 4-thread steer p50 is 0.29 to 0.31 ms (2.8x), the serial grid phase is what bounds the rest. The same binary gives the same state digest at 1 and 4 threads and on gpc21 (i7-11700KF) and deb19 (both glibc 2.41), at 400, 800, 1,000, 1,200, 1,600 and 3,600 ticks. gpc21 numbers (loaded, provisional) were about 0.7 ms p50 and 1.1 to 1.2 ms p99 at 1 thread on the gate scenario.

Job system: not needed. A worker cannot create an arena, but the steer phase allocates nothing: every array is laid out at setup, each agent iteration writes only its own entries, and pieces of 64 agents are taken off one atomic cursor. The whole scheduler is `core/battle/runner.pmr`: persistent workers woken by a one-slot channel each, and a WaitGroup the caller waits on. A job system would be needed only for tasks that allocate or differ in kind (path queries, siege navigation), and then each worker is handed its own arena at setup.

Language against design, same host, 1 thread, p99 (ms), gate scenario / crush:
- Language: `--release` against `--release --unchecked` (bounds, overflow, divide and conversion checks off) is 1.36 / 3.85 against 1.15 / 3.14, so the checks cost 15 to 19 percent. The generated C (`--emit-c`) is plain scalar C: each index is a compare and a panic branch, `/` and `%` carry zero and -1 guards, array headers are reloaded through the world pointer. No hot loop was moved to C, since the gate is met with room and the language cost is that small.
- Design (content, so moddable): `cell_size` 2 m, as shipped, scans about 25 candidates per agent for separation where about 1 in 100 touches (1 in 14 in the crush); 1.4 m (the validated minimum) gives 1.43 / 3.16, 4 m gives 2.46 / 8.29 and puts the crush over the gate. `retarget_ticks` 1 gives 3.34 / 7.90, 32 gives 1.25 / 3.23. Counted on gpc21 over 1,000 ticks: the gate scenario scans 127,000 separation and 101,000 target candidates a tick, the crush 461,000 and 229,000, about 3 ns of steer time a candidate. Idle agents scanning for targets across 81 cells is most of the gate scenario's cost before contact.
- Debug builds take about 2 to 3 times as long (4 threads p99 4.9 ms on gpc21).

Bad content is refused at load with the key at fault (checked by hand: unknown key, missing key, bad unit name, duplicate id, negative radius, cell_size under two radii, drop_range under acquire_range, a formation off the field).

`mise run check` passes. Commits: content loader, sim and bench.

## Harvest
- [ ] learning: performance, language. pomar `--release` keeps bounds, overflow, divide and conversion checks, which cost 15 to 19 percent of a tick of this scalar sim code against `--unchecked` on deb19; the C it generates is plain scalar (vectorisation not inspected), about 3 ns of steer time per grid candidate.
- [ ] learning: performance, our design. The grid's `cell_size` and `retarget_ticks`, both content, move the tick more than the language does: 4 m cells put the packed worst case over 8 ms at 1 thread. Content validation only guards the lower bound; a bench on the crush scenario guards the rest.
- [ ] learning: performance, language and library. Fork-join over `std/thread` (persistent workers, a one-slot `Channel` each to wake them, a `WaitGroup` to join, an `AtomicInt` cursor over 64-agent pieces) needs no job system and gives 2.2x to 3.4x at 4 threads on deb19; the serial grid build and wake latency bound it, and a worker occasionally takes 5 to 7 ms to wake (worst ticks).
- [ ] learning: correctness, language and library. The same binary gives bit-equal sim state at 1 and 4 threads, and on an i7-11700KF and an i5-7500 with glibc 2.41, with f32 sin, cos and atan2 from libm in the formation step. Windows (MSVC) and a different glibc are untested and are what a replay or lockstep would have to prove before trusting it.
- [ ] learning: friction, language. Threads: a worker takes `mut worker: Worker` to read `*mut` pointers out of its argument, `let own` is needed for an Array of Threads, and a pointer to the caller's local world is accepted at spawn; each took one compile round. Imports without a leading dot resolve from the project root, so `import "content"` inside `core/battle` found the root `content/` folder and had to be `"./content"`.
- [ ] learning: friction, language. std/json gives a parsed tree and no schema, so strict loading (every key asked for, unknown keys refused, ranges, names) is ours: `core/content/reader.pmr`, about 170 lines, shaped after darg-pomar's.
- [ ] decision: the sim runs on f32 SoA arrays with a double-buffered position and velocity, serial march, grid and resolve phases and a parallel steer phase, so outcomes do not depend on the thread count.
- [ ] decision: the sim reads no clock; benches time phases through a block `tick` calls after each phase.
- [ ] backlog: a cheaper idle target search (skip it while no enemy formation is within acquire range plus formation extent), and a parallel or sparser grid build (32,000 cells zeroed and summed a tick on the gate field), if a richer sim eats the headroom.
- [ ] backlog: a determinism check beyond the digest at the end: a per-tick digest compared between two runs, and a Windows run, before netcode relies on replay.
- [ ] process: bench numbers over a 2 minute battle include approach, contact and the thinning end; a gate that must hold at the worst moment wants the crush scenario in the bench runner, which this slice added as a second scenario.

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 content loader, sim phases, fork-join runner and the bench written; first numbers on gpc21
- 2026-12-19 measured on deb19 at 1 and 4 threads; gate met
