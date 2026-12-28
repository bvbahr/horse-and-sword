---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - A scripted scene ends at the same tick with the same number alive at 15 and at 60 frames a second
  - Hosted --shots runs pace their own host by fixed frame steps (same stepped host and fixed scene clock as --bench, with zero wall-clock reads between script and host per L-3N7PI5E7JYYIYQRW) so writing PNGs never falls behind the script or causes OrdersLost
  - A hosted scripted battle with a steered avatar ends at the same tick with the same alive count across slow and fast frame rates (15 fps vs 60 fps wall-clock pauses) under both --bench and --shots, verified by automated tests, cross-OS pomar check, and all mise gates
---

# task/stepped-shots-determinism

## Purpose
Make hosted `--shots` scripted battle runs step their local host by fixed frame steps (just like `--bench`, with zero wall-clock reads between script and host per `L-3N7PI5E7JYYIYQRW`) so slow frame rates or PNG disk writes never fall behind the script, drop orders, or alter battle outcomes between builds or runs.

## Scope
In:
- `client/main.pmr`, `client/stage.pmr`, `client/stepped.pmr` (and unit tests under `client/`):
  - Enable stepped local-host pacing (`stepped_run`) for hosted `stage::Mode.Shots` alongside `stage::Mode.Bench` (while leaving `--join --shots` on `Pace.Real` when attached to a remote server).
  - Audit and eliminate any remaining wall-clock reads between script, avatar/orders, stage timing, and local host in `Mode.Shots` (`L-3N7PI5E7JYYIYQRW`), including `served::Served.join` flags, shot interval timing, and silence/timeout behavior during long PNG writes.
  - Add automated unit tests and empirical hosted `--shots` repeatability verification on a steered-avatar scripted battle (fast vs slow wall-clock frame rate, e.g., ~15 fps vs ~60 fps / PNG write pauses), verifying identical battle end tick, alive count, zero `OrdersLost`, and repeatable shot frames.
Out: Do NOT touch `core/net/{serve,room,snapshot}*` (held unit `U-BEQ7FPYBCPD7QM6Z`), `client/{gait,observer,served,units}.pmr` (`steps-back-at-a-halt`), `client/pose*` (`sideways-slashes`), `core/battle/*` or `core/save/*` (`foot-speed-and-halt-ease`), `mise-tasks/smoke` or `dev/smoke*` (`U-JG4XRI7AJ2KUDN3A`), or `.work/`.

## Context & constraints
- Independent M2 product task promoted from `B-W5P2FV6P64IVYUKL` under `milestone/m2-readable-melee` (`U-YYHEYD4N4Z4PVPFX`); directly enables repeatable before/after `--shots` comparisons for remaining M2 visual slices and `s-m2-gates`.
- Must honor `L-3N7PI5E7JYYIYQRW`, `L-PQYCQFSJKAEN6MVE`, `L-AUIYW6R2PN5HCQPB`, `L-4PD26NVFJFFLTTBW`, and `L-W6M6BN45BKMXYMGD`.

### Origin
Promoted from backlog: B-W5P2FV6P64IVYUKL A scripted battle ends the same whatever the frame rate

### Why
A scripted battle ends in one of two ways by the client's frame rate, since the player's figure sends its input once a frame. In render_gate_crush side 1 wins at tick 1847 or side 0 at tick 1841, with about 1,930 or 1,885 alive. Runs of two machines or two builds are then not of the same battle, and the render gate has to throw away those that ended otherwise.

### Done-when
- A scripted scene ends at the same tick with the same number alive at 15 and at 60 frames a second

### Notes
From the review of the split render gate (U-7AEHCJFH7PQATUOG, 2026-12-24). What it costs today is small: the most blocks drawn are 145,402 against 145,406.
- 2026-12-24: met for a bench that hosts its own battle, which goes by the frame since U-7AEHCJFH7PQATUOG. Left: runs that go by the clock, such as those for screenshots.
- 2026-12-24: pictures of a hosted scene (--shots) do not repeat on one build, so two builds cannot be compared by them; a trial build whose host went by the frame there too, as under --bench, repeated to within 17 pixels (one condition, stepped_run in client/main.pmr).


## Next
Launch Slot 1 coder worker in worktree `/scratch/agent1/horse-and-sword/stepped-shots-determinism` to wire stepped host pacing for hosted `--shots`, eliminate any remaining wall-clock leakage between script and host, and verify deterministic repeatability across frame rates.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
