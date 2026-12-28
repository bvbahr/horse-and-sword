---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Player thrust horse-stop latency and missed-rear rate are diagnosed and reduced or bounded by tests
---

# task/spear-stop-latency-and-rears

## Purpose
Diagnose and reduce (or cleanly bound with tests) the two remaining spear-stops-horse edge cases harvested from `U-UW6NPEEBB6R3ZIVY`: enemy riders stopping a network round trip late (~1.2 m further on at 100 ms RTT) when struck by a player's own spear thrust, and ~1 in 45 true horse stops drawing no rear animation.

## Scope
In: diagnosing exact root causes of both (a) player-thrust horse-stop latency at 0/100/200 ms RTT (`core/net/fight.pmr`, `core/net/room.pmr`, `core/battle/sim.pmr`, `client/served.pmr`) and (b) ~1 in 45 true stops missing the rear animation in `client/idle.pmr#step_track_horse` / `client/served.pmr` (including 1x/2x/4x battle playback and snapshot cadence); implementing clean fixes (keeping sim deterministic, 1t/4t `net:hash` unchanged, save/resume parity intact, zero false rears) and deterministic regression tests bounding both rates/latencies.
Out: AI foot-spear lead timing (`B-HQWJ7LSHXAKAGCGN`), braced pikes / couched lances (`B-3G3MYWJ3FFC35SHS`), changing spear-stop combat rules (`D-2YLXXFG42LOA5CWF`), or owner art/feel changes to the rear animation curve.

## Context & constraints
- `D-2YLXXFG42LOA5CWF`: only an unguarded head-on thrust stops a horse; a shielded thrust does not.
- `D-E22YCOJGAHQXU3YE`: an unsteered player horse is never turned by its velocity.
- `L-UKYQZ5SWCLH2U5RZ`: mounted stop/rear animation (`client/idle.pmr#step_track_horse`) uses battle time so 2x/4x playback never causes false rears.
- `D-JDH7BADN6R2JFRAF`: the host trusts a player's screen within 1 m and 500 ms.
- `D-KSMQEL3N5LEDM44G`: the host judges every player's blow and every blow at an avatar.
- `U-WDOQFFUJIEZZERGP` (`task/player-horse-stands`) just landed on `main`: a stopped player horse now stands for `horse_stop.stand_ticks` (27 ticks / 0.9 s) and syncs `AvatarState.halted_ticks` (wire `handshake::VERSION = 22`).
- Origin evidence (`U-UW6NPEEBB6R3ZIVY`): independent review found 226/228 true stops reared at 1x and 2x, 244/245 at 4x (0 false rears), and a player's own thrust stops an enemy rider ~1 RTT late (~1.2 m further on at 100 ms RTT).

### Origin
Promoted from backlog: B-BCEEBWD2S6O2XQL2 Player thrust stops a horse a round trip late and rare missed rears

### Why
A player's own thrust stops an enemy rider a network round trip late (about 1.2 m further on at 100 ms RTT), and about 1 in 45 stops draws no horse rear.

### Done-when
- Player thrust horse-stop latency and missed-rear rate are diagnosed and reduced or bounded by tests

### Notes
Harvested from U-UW6NPEEBB6R3ZIVY (task/a-spear-stops-a-horse).


## Next
Launch Slot 2 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/spear-stop-latency-and-rears` to diagnose both issues, write disproving bounds, fix cleanly, and verify with deterministic tests and all 5 gates.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
