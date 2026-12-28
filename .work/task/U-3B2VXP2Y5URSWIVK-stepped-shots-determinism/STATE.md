---
phase: finalize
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
Finalized and ready to close after all gates passed on `main` (`806feadb`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commits `f7da68ab` (*Pace hosted --shots runs by fixed frame steps*) and `aa6061df` (*Test hosted stepped loop across fast, slow, and stalled frames*) merged `--no-ff` into `main` at `806feadb` (strictly 6 files under `client/`: `client/{main,main_test,stage,stage_test,stepped,stepped_test}.pmr`, `+1133/-304`).
- Hosted `Mode.Shots` now enables `stepped_run` via `paces_host(mode, joined)` alongside `Mode.Bench` while keeping `--join --shots` on `Pace.Real`; `client.scene_s` advances at the top of the frame callback before `melee`/`stands`/`stance`/`avatar.steer`/`spectate_gate`/`client.take`, and `stepped::finish()` drains final-frame allowed ticks before `served::close`/`stop.store(true)`.
- Automated UDP-loopback hosted integration tests in `client/main_test.pmr` (4 mutation-verified tests covering `Mode.Shots` and `Mode.Bench` across fast, 15 fps, PNG-stalled, and even-frame runs) plus 9 pure-helper unit tests in `client/stage_test.pmr` prove identical battle end ticks and alive counts across frame rates with zero `OrdersLost` (client suite grew from `244` to `256` tests, all passing).
- Independent review (`astra`, Verification Pass 1, pane `%67`): `APPROVE` (`0` High, `0` Medium, `0` Low within scope). Note from Round 1 Low qualification: zero wall-clock reads remain between script and host in the deterministic stepped path; two excluded out-of-scope wall-clock sites remain (`client/served.pmr:816,1166` `Reach.send` telemetry only; `core/net/serve.pmr:600-602,621-623` UDP packet-loss outcome retransmit timing only), and minor UI-flash/comment cleanups are tracked in `B-DHISWUTNWZAZ2CJZ`.
- Post-merge verification on `main` (`806feadb`):
  - Cross-OS `pomar check . --os linux|macos|windows --deny-warnings`: `0` warnings / `0` errors (`237.3 ms`, `221.9 ms`, `322.0 ms`); `./toolchain/check-line-starts.sh`: PASS.
  - `mise run check` (`94.11s`): `core` `342/0`, `client` `256/0`, `server` `2/0`, `dev` `3/0`, `bench/*` `9/0`, `check:records` `ok (1 root)`.
  - `mise run check:traps`: `342 passed, 0 failed`.
  - `mise run net:hash` (`14.62s`): tick `3600`, alive `3477`, hash `0x9794cfeb499a165c` (`1T == 4T`).
  - `mise run save:resume` (`26.18s`): 4/4 scenarios `300/300` identical digests and save bytes (`5075536`, `5075536`, `1127946`, `3288500`).
  - `mise run smoke` (`260.90s`): all 10 parts green including `smoke-resume`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: Advance stepped `scene_s` before frame reads and drain final ticks before closing host — `L-4XIYP55GVGNH7SNP`
- [x] backlog: Audit remaining client wall-clock UI flash and stale stepped comments — `B-DHISWUTNWZAZ2CJZ`
