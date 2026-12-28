---
phase: finalize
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
Finalize and close `U-RSW4N2NHQMOVTSTB`.

## Evidence
- **Commits:** `6ab927f` (rebased onto `main` `34f0ab9`: authoritative `agent_code::HALTED` bit, handshake v23, battle-clock `battle_s` rear timing independent of `still_weight`, `rewind::History` velocity in Save v25 + `sim::check_horse_at`, `view_clock::peek_s` + `Served.take` clock-before-`say()` ordering, monotonic nearest-tick `fighter::stamp_at` + integer-stamp `tire()`), `f0fad7b` (Fix Round 1: stable `agent.agent` keying for `pose::Track.settle`, production `Served` loopback path in latency regression test with empirical mutation checks, `VELOCITY_MOST = 1000.0` bound in `rewind::get`), merged `--no-ff` into `main` (bit-identical to `f0fad7b`).
- **Part A (missed & false rears):** Eliminated both missed surviving rears (`467/467` reared, 0 missed) and false rears (`0` across observer, served, 1x/2x/4x, 100 ms frames, and M0 link — eliminating a 441–708 served far-block extrapolation false-rear flood and 129/246 100 ms-frame misses).
- **Part B (player thrust horse-stop latency):** `36/36` stops with `0.00 m` overshoot at 100 ms clean and M0 link; `36/36` post-land swerve stops at 200 ms RTT (up from `0/36`); production `Served` loopback test (`client/served_test.pmr#test_e2e_player_thrust_horse_stop_latency_bounds_across_rtts_and_phases`) confirmed failing immediately when either `seen_now()` stamping or `take()` clock ordering is reverted.
- **Independent review (`astra`):** Round 1 (`horse-and-sword.spear-stop-latency-review`) raised 2 Mediums + 1 Low; Fix Round 1 (`f0fad7b`) resolved all 3; Verification Pass 1 returned **APPROVE** (0 High · 0 Medium · 0 Low, rebase clean).
- **Full verification gates on merged `main`:** `mise run check` PASS (`core` 307/307, `client` 220/220, remaining suites 3/3, 2/2, 3/3; `[check:records] ok (1 root)`, `pomar fmt --check`, REUSE clean), `mise run check:traps` PASS (`307/307`), `mise run net:hash` PASS (`0x9794cfeb499a165c`, 1t/4t agree, bit-identical to `main`), `mise run save:resume` PASS (`300/300` × 4, byte-identical final saves), `mise run smoke` PASS on identical tree `f0fad7b` (`212.91s`, 0 dropped snapshots, 0 starved frames).

## Harvest
- [x] learning: `L-J2D6FDB3DGPGJEQX` — Drive horse rears from an authoritative halt bit and key pose settle tracks by stable agent id
- [x] learning: `L-N4TVZ5IRCX3WI5JF` — Rewind target velocity for spear-stops and stamp melee releases with the current frame view clock
