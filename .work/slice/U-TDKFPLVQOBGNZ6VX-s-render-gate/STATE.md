---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents render at 1920x1080 on gpc21 under the quiet-host runner at 60 fps with p99 at least 30 fps, host server and client together, along the scripted camera path of s-battle-render
  - The loopback encode cost is reported separately
  - The owner checks turd1 by hand with 1,000 agents at 1920x1080, single player (host and client on turd1), aiming at 60 fps with p99 above 30, with no gate, and the result is recorded in Evidence (D-SI2UIL3H3IARI4KM)
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-render-gate

## Purpose
Run the render gate with the host server and the client on one machine, as a single-player host runs them.

## Scope
In: The gate run, with the real sim from s-battle-sim.
Out: Tuning beyond what the gate needs, and any gate on turd1.

## Context & constraints
Single player runs the same host server on loopback, so the gate measures server and client together (D-BL4EQ7G7ZG3F3M3I). gpc21's GPU is free (the owner freed it), but the host is shared, so a gate run waits for a quiet load.

## Next
Take the gate on gpc21: `mise run bench:gate -- --bench render-gate render`, then the full-detail record with `--bench render-gate-full`, and record both with the loads in Evidence. The turd1 check is the owner's, by hand, afterwards.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 owner: netcode-model answered snapshots-66ms; the loopback encode measured is the 20 Hz snapshot encoder
- 2026-12-19 phase initialize → execute
- 2026-12-19 the client draws a battle its own host thread runs and sends over the loopback (render_gate scenario, benches render-gate and render-gate-full)
