---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-21
success_criteria:
  - Players and AI share Layer 0 combat constraints (race-free guard/swing mutual exclusion on authoritative timeline, foot stance speed cap, mounted slow pivot and release-time heading reconciliation, front-arc read perception and threat priority, clean ownership transfer)
  - Companies run a serial Company Brain (content-driven professional_line, levy_mob, cavalry_wing profiles; kinematically bounded wheeling with feed-forward; contact hysteresis and pressing; within-file rank closing; slot-anchored non-deadlocking leash)
  - AI facing is visible on clients via quantized Quant.face while keeping horse body heading distinct from rider torso facing, verified against net upload and datagram budgets
  - All static checks, smoke tests, 1-thread vs 4-thread determinism (including professional company fixture), save/restore continuation, battle benches, and owner visual comparison captures on dert pass
---

# slice/s-company-brains

## Purpose
Reconcile AI and player Layer 0 physical combat constraints and introduce a content-driven serial Company (Formation) Brain so disciplined companies march, wheel, hold, press contact, and close ranks as cohesive bodies while levies fight loosely — establishing the cross-tier seams for future individual soldier and tactical brains.

## Scope
In:
- Increment 1: Shared combat invariants (race-free guard/swing intents, authoritative player guard exclusion on `[release, land]`, guard commitment policy, front-arc read gating & threat priority, shared foot `stance_share`, explicit combat ownership on takeover/release and client ownership-tick stamping across `embody` and initial/reconnect `anchor`).
- Increment 2: Mounted heading parity (per-agent `heading` + deterministic fixed-point slow stationary pivot, release-time heading in rewind/judging, `AvatarState` heading reconciliation, valid start-arc AI check).
- Increment 3: Company content (`content/battle/companies.json`), formation structural state (`u32` `slot_index`), save/wire version 12 (reconciled with `origin/main`'s `s-gore` v11), digest & restart-only live-reload validation (`Reloader.restart_pending` latched before fallible load/retune, covered by `dev/battle/reload_test.pmr` in `check:static`).
- Increment 4: Disciplined company manoeuvre (`core/battle/company.pmr`: immutable pre-step snapshots followed by company evaluation and commit with zero formation-index bias, occupied-body centroids, exact symmetric 2D OBB-to-OBB `frontage_clearance`, directional front contact, kinematically bounded wheeling with feed-forward, contact hysteresis & pressing, within-file rank closing with player slot reservation, slot-anchored non-deadlocking leash & staggered rear-rank self-defense).
- Increment 5: AI facing visibility on clients (quantized `Quant.face`, horse body vs torso separation, wrap-safe visual smoothing & low-speed hysteresis around `turn_above_mps`), benchmarks (opt-in `--workload` combat counters and `--model wheel` sustained 5k wire stress with exact 1 ms sliding window and initial-arrival starvation checks), and owner visual comparison captures on dert.

Out:
- Individual soldier brains per veterancy/weapon/role (B-BRJRCT7LUADWGP3N, B-LAUSP74POXC4JWN3 — follow-up slices).
- Tactical/strategic side commander overhaul (`core/battle/ai.pmr`).
- Proactive front-rank guard (deferred to opt-in experiment after baseline).
- Cavalry charge / collision / pass-through / rally cycle (B-3G3MYWJ3FFC35SHS — tracked as part of overall combat-brains effort, deferred until charge mechanics arrive).
- Phalanx shield-wall guard-while-striking exception (B-DWOTJ6AUMZ7TTODA).

## Context & constraints
- Revised plan: `gpc21:/opt/coding/share/horse-and-sword/combat-brains/plan.md` (reviewed by `openai-codex/gpt-6.3-astra` medium in `plan-review-astra.md`).
- Implementation reviews (`openai-codex/gpt-6.3-astra`, medium):
  - Round 1 (`impl-review-astra.md`): `http://10.11.1.21:8766/_/s/totmyigwos` — all M1–M5, S1–S8, N1–N5 integrated in `31e434e`, `c7bd314`, `6ed3195`, `b000bf2`, `636d2e4`.
  - Round 2 (`impl-review-astra-r2.md`): `http://10.11.1.21:8766/_/s/efymfk3klr` — R2-M1, R2-M2, R2-S1, R2-S2, R2-S3 integrated in `29be9c7`, `bcbd385`, `18ee684`.
  - Round 3 (`impl-review-astra-r3.md`): `http://10.11.1.21:8766/_/s/ftqymv6j6o` — approved on `18ee684` (`75d509f`); `origin/main` (`9601a48`) merged and reconciled to save/wire v12 in `5087f1c`.
- N4 fixture intent (`content/render/scenarios/render_gate_spectate.json`): seats the spectate gate on central front-rank member 12 (instead of a corner member) with updated camera-transition timestamps so the `professional_line` clash stays centered in frame while preserving both free-camera transitions and the march-order verification.
- Must preserve `D-K3DMTQMUGWL5MFSR` (f32 SoA, parallel `steer` race-free, bit-equal 1 vs 4 threads), `D-JFDQ6A6CB3YQXBCW` (wind-up keeps target), `D-MH5F4IX5YALQHA3Y` (host authoritative), `PILLARS.md` (content holds values, fail-closed load), 8 ms p99 battle sim budget at 5k agents (`L-UYSWFZZEQBIVWCNK`), and 3.0 Mbit/s / 1,200 B net upload budget.
- Branch `company-brains` in worktree `gpc21:/scratch/agent2/horse-and-sword/company-brains` (base `a2f528a`).

## Next
PR open against `main` for owner review and merge; once merged, finalize `slice/s-company-brains` (promoting/dropping `## Harvest`) and prune the `company-brains` worktree.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
All code verification below was run sequentially in a single unified pass against exact integrated commit `5087f1c` (`5087f1c37250d34cac7b855c1ac3696e6f3b0c8e`, merging `origin/main` `9601a48` and advancing save/wire formats to v12, recorded in `verify-v12.log`; this `STATE.md` update is a records-only follow-up commit). Visual captures on dert were taken at `1e13786`.
- Static checks & tests (`5087f1c`): `mise run check` passed (**182 passed, 0 failed**: `core` 98, `client` 83, `dev` 1; `pomar check . --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, `shellcheck`, `dp check` clean).
- End-to-end smoke (`5087f1c`, integration check on software Mesa `llvmpipe`, not client perf certification): `mise run smoke` passed all live client/server/render gates (`render_gate`, `render_gate_follow`, `render_gate_command`, `render_gate_melee`, `render_gate_look`, `render_gate_spectate`, `strike_apart`, `crush`, `smoke-resume`).
- Determinism & saves (`5087f1c`): `net:hash` 1t==4t (5,040 agents, 1,200 ticks, `0x5d87eeff54b56581`, 8 take-overs, 2 soldiers given up); `save:resume` 1t==4t (5,040 agents, save **v12** at tick 2415, 300/300 post-resume ticks bit-identical `0x13ee910307b3e528`, tick 2715 saves identical `2,905,200` B); synthetic high-tick continuation (`tick = 2_000_000`), v11 older-version refusal, and ownership-boundary save/restore regression tests pass.
- Battle benchmarks (`5087f1c`, gate `<= 8.0 ms` p99):
  - `crush` (5,000, 600 t): 1t `2.247 / 4.153 ms` (`march` `0.045 / 0.092 ms`), 4t `0.809 / 1.574 ms` (`march` `0.040 / 0.088 ms`), `within`, identical digest `0x69a5d73ca6dc5475`.
  - `bench` (5,000, 3,600 t): 1t `0.995 / 1.679 ms`, 4t `0.484 / 0.815 ms`, `within`, identical digest `0xd19cfbf02020648b`.
  - `coop` (5,040, 3,600 t): 1t `0.936 / 1.579 ms`, 4t `0.471 / 0.792 ms`, `within`, identical digest `0x2b526d8535e521f8`.
  - `hosting coop` (5,040, 8 seats, 1,800 t): `1.379 / 2.267 ms` (`within`), 1,067 avatar blows struck, 1,065 ruled, 483 at avatars told, digest `0xc508c065f025b1da`.
- Combat workload counters (`bench-battle --workload`, `5087f1c`, opt-in `Steer -> Resolve` boundary with no per-agent collection when disabled; absolute post-branch measurements — `windups_begun` counts started swings while `hits+blocks+misses` count completed swings, `mean_contact` averages across all formations including non-contacting ones, and `engaged_share` tracks engaged posture share):
  - `crush` (5k `brawl`, 600 t): mean_targets `3,348.2` (peak `4,305`), mean_in_reach `1,883.4` (peak `2,229`), windups `63,423`, hits `34,989`, blocks `6,536` (`15.7%`), misses `20,316`, rear inactive `0`, contact `4/4` mean `19.69 s` (max `19.87 s`), engaged `100.0%`.
  - `bench` (5k company profiles, 3,600 t): mean_targets `496.8` (peak `851`), mean_in_reach `240.3` (peak `390`), windups `39,114` (`r0` 12,351 / `r1..active` 26,763 / `rear` 0), hits `22,334`, blocks `5,086` (`18.5%`), misses `11,374`, mean_scatter `10.9%`, mean_lag `0.35 m`, contact `4/6` mean `67.81 s` (max `106.57 s`), engaged `57.4%`.
  - `coop` (5,040 company profiles, 3,600 t): mean_targets `285.1` (peak `756`), mean_in_reach `218.0` (peak `506`), windups `45,992` (`r0` 19,816 / `active` 19,884 / `rear` 6,292 self-defense), hits `26,942`, blocks `5,085` (`15.9%`), misses `13,200`, mean_scatter `0.3%`, mean_lag `0.04 m`, contact `13/20` mean `31.36 s` (max `63.43 s`), engaged `25.7%`.
  - `spectate` (150 `professional_line`, 1,200 t): mean_targets `58.9` (peak `123`), mean_in_reach `50.9` (peak `116`), windups `2,948` (`r0` 1,616 / `r1` 1,160 / `rear` 172), hits `1,887`, blocks `430` (`18.6%`), misses `591`, contact `2/2` mean `33.30 s` (max `33.37 s`), engaged `87.1%`.
- Net & melee benchmarks (`5087f1c`):
  - `bench:net` `eight` snapshot (sampled sliding window): mean `0.478` / worst client `0.535` / worst 1 s `0.774 Mbit/s` <= `3.0 Mbit/s` (`within`); `108/108` orders p50 `185.0 ms`, p99 `237.0 ms`, worst `248.0 ms` (`within`, `0 late`); 3-seed pool (`324/324` orders): p50 `186.0 ms`, p99 `242.0 ms`, worst `250.0 ms`, `0 over 250 ms` (note: individual 1%-loss jitter draws near the theoretical 250 ms envelope can occasionally exceed 250 ms on a single packet, as observed at `261 ms` on `636d2e4`); `0` inexact / `0` unusable / `0` starved / `0` snaps.
  - `bench:net` `five` snapshot (10 s): mean `0.379` / worst 1 s `0.768 Mbit/s` (`within`); orders literal `OVER` (`15/16` shown, `0 late`, worst `214.0 ms`; pre-existing `five.json` schedules order 16 at `9.992 s`, 8 ms before cutoff on a 100 ms RTT link).
  - `bench:net` `lockstep`: `0` stalls, `0` desyncs / 273 digests, `108/108` orders p50 `213.0 ms`, p99 `239.0 ms`, worst `240.0 ms` (`within`).
  - `bench:melee` (5 seeds pooled): `0` clicks/held > 33 ms (`-97.4` / `-65.1 ms` p50), `0` defence > 200 ms (`134.4` p50 / `168.9` p99 / `177.8 ms` worst; `64` stopped, `288` hit).
- Sustained 5k mass-wheel wire stress (`bench-net --model wheel --seconds 10`, `5087f1c`, exact 1 ms sliding 1-second ring & initial-arrival starvation): single-tick controlled 5k delta (`far_every = 1`, prefixed, MTU 1,200 B): steady `831 B`, constant-velocity moving control `4,935 B`, moving+wheel `13,950 B`, pure incremental facing `9,015 B` (`max_datagram 1,192 B`); sustained 10 s moving + ~30 deg/s wheeling + melee (20 Hz, 100 ms RTT, 20 ms jitter, 1% loss, UDP/IP + prefix headers): mean `0.839 Mbit/s`, exact worst 1 s window `1.166 Mbit/s` <= `3.0 Mbit/s` (`within`), `987` sent / `9` lost, max prefixed datagram `1,200 / 1,200 B`, `0` inexact, `0` unusable, `0` starved.
- Visual showcase & benchmark report published on dert: http://10.11.1.21:8766/_/s/w4xyndwz4l (folder: http://10.11.1.21:8766/_/s/4ew5qb7bvk, shelf gpc21:/opt/coding/share/horse-and-sword/combat-brains).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: auto-clear server-side `at.press` in `core/net/fight.pmr` when a player's held cock expires past `hold_ticks` without a release or guard event (pre-existing edge case noted in Round 2 review).
