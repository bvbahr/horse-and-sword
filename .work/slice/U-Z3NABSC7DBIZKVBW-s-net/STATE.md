---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 'Under the fixed test conditions (8 players: the host and 7 headless bot clients; 100 ms round trip, 20 ms jitter, 1 % packet loss), the host''s upload per player is measured for snapshots and for lockstep of orders, and stays at or below 3 Mbit/s per player (D-SI2UIL3H3IARI4KM)'
  - Under the same conditions orders take effect within 250 ms
  - Under the same conditions the own avatar responds in the same frame, and a visible correction never snaps more than 0.25 m
  - State hashes after N ticks are compared on Linux and on the Windows CI build, as a one-off run recorded in Evidence; the CPUs differ, so the comparison spans compilers and CPUs
  - That pomar's std/net has no UDP is recorded as evidence for the evaluation
  - 'The report draws the line between avatar prediction here and the deferred avatar melee latency item: prediction of movement here, the feel of directional melee later'
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-net

## Purpose
Settle the battle netcode model: snapshots against lockstep of orders, with the avatar's responsiveness under latency. It builds on the sim of s-battle-sim.

## Scope
In: A two-model netcode comparison on the battle sim, with avatar prediction.
Out: Directional melee feel, siege navigation and the campaign's netcode.

## Context & constraints
The estimate of about 3.8 Mbit/s per client for 2,000 agents of snapshots (8 bytes each, 30 Hz, no deltas) is a rough figure, so this spike measures. Lockstep needs identical floats across machines, where the compiler and its flags matter more than the CPU.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Both models run in `bench/net` (`mise run bench:net`); `bench/net-hash` prints the battle hash (`mise run net:hash`) and `windows.yml` has the step for it. Next: record the measurements below, then the report.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the s-net bandwidth per player (set in D-SI2UIL3H3IARI4KM)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-net → slice/s-net (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 bench, hash printer, mise tasks and the Windows hash step written
- 2026-12-19 net modules written: link simulator, UDP shim, bit codec, snapshots, lockstep turns, avatar prediction
