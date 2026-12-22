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
- Increment 1: Shared combat invariants (race-free guard/swing intents, authoritative player guard exclusion on `[release, land]`, guard commitment policy, front-arc read gating & threat priority, shared foot `stance_share`, explicit combat ownership on takeover/release).
- Increment 2: Mounted heading parity (per-agent `heading` + deterministic fixed-point slow stationary pivot, release-time heading in rewind/judging, `AvatarState` heading reconciliation, valid start-arc AI check).
- Increment 3: Company content (`content/battle/companies.json`), formation structural state (`u32` `slot_index`), save/wire version 11, digest & restart-only live-reload validation.
- Increment 4: Disciplined company manoeuvre (`core/battle/company.pmr`: immutable pre-step snapshots followed by company evaluation and commit with zero formation-index bias, occupied-body frontage clearance, directional front contact, kinematically bounded wheeling with feed-forward, contact hysteresis & pressing, within-file rank closing with player slot reservation, slot-anchored non-deadlocking leash & staggered rear-rank self-defense).
- Increment 5: AI facing visibility on clients (quantized `Quant.face`, horse body vs torso separation, wrap-safe visual smoothing & low-speed hysteresis around `turn_above_mps`), benchmarks (including `--workload` combat counters and `--model wheel` sustained 5k wire stress), and owner visual comparison captures on dert.

Out:
- Individual soldier brains per veterancy/weapon/role (B-BRJRCT7LUADWGP3N, B-LAUSP74POXC4JWN3 — follow-up slices).
- Tactical/strategic side commander overhaul (`core/battle/ai.pmr`).
- Proactive front-rank guard (deferred to opt-in experiment after baseline).
- Cavalry charge / collision / pass-through / rally cycle (B-3G3MYWJ3FFC35SHS — tracked as part of overall combat-brains effort, deferred until charge mechanics arrive).
- Phalanx shield-wall guard-while-striking exception (B-DWOTJ6AUMZ7TTODA).

## Context & constraints
- Revised plan: `gpc21:/opt/coding/share/horse-and-sword/combat-brains/plan.md` (reviewed by `openai-codex/gpt-6.3-astra` medium in `plan-review-astra.md`).
- Initial implementation review (`impl-review-astra.md`): `http://10.11.1.21:8766/_/s/totmyigwos`. All M1–M5, S1–S8, and N1–N5 findings integrated in commits `31e434e`, `c7bd314`, `6ed3195`, `b000bf2`, `636d2e4`.
- N4 fixture intent (`content/render/scenarios/render_gate_spectate.json`): seats the spectate gate on central front-rank member 12 (instead of a corner member) with updated camera-transition timestamps so the `professional_line` clash stays centered in frame while preserving both free-camera transitions and the march-order verification.
- Must preserve `D-K3DMTQMUGWL5MFSR` (f32 SoA, parallel `steer` race-free, bit-equal 1 vs 4 threads), `D-JFDQ6A6CB3YQXBCW` (wind-up keeps target), `D-MH5F4IX5YALQHA3Y` (host authoritative), `PILLARS.md` (content holds values, fail-closed load), 8 ms p99 battle sim budget at 5k agents (`L-UYSWFZZEQBIVWCNK`), and 3.0 Mbit/s / 1,200 B net upload budget.
- Branch `company-brains` in worktree `gpc21:/scratch/agent2/horse-and-sword/company-brains` (base `a2f528a`).

## Next
Run follow-up read-only 6.3-astra (medium) re-check on `company-brains`, then confirm with owner on syncing `origin/main` (includes `s-gore` save/wire v11 -> bump to v12) and opening the PR.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Post-review checks on `636d2e4`: `mise run check` (76 test groups passed, 0 failed; `dp check`, `reuse lint`, `pomar fmt --check`, `shellcheck` clean); `mise run smoke` (all render gates, server join, held-strike judging, `smoke-resume` passed).
- Determinism & saves on `636d2e4`: `net:hash` 1t==4t (5,040 agents, 1,200 ticks, `0x92096e21a66663aa`); `save:resume` 1t==4t (5,040 agents, save v11 at tick 2415, 300/300 post-resume ticks bit-identical `0x754af7a40dc9d802`, tick 2715 saves identical `2,864,880` B); synthetic high-tick continuation (`tick = 2_000_000`) and ownership-boundary save/restore regression tests pass.
- Battle benchmarks on `636d2e4`: `crush` p99 `4.311 ms` (1t) / `5.698 ms` (4t) <= `8.0 ms` gate (`march` p50 `0.070 ms`, identical digest `0x69a5d73ca6dc5475`); `bench` p99 `1.970 / 4.812 ms` (`0xdc8f82a7cfc66850`); `coop` p99 `1.776 / 4.145 ms` (`0x80dbd632095fcea1`); `hosting coop` p99 `2.420 ms` (1,067 avatar blows struck, 1,065 ruled, 507 at avatars told).
- Combat workload counters (`bench-battle --workload`, `636d2e4`):
  - `crush` (5k `brawl`, 600 t): mean_targets `3,348.2` (peak `4,305`), mean_in_reach `1,883.4`, windups `63,423`, hits `34,989`, blocks `6,536` (`15.7%`), misses `20,316`, rear inactive `0`, contact `19.69 s`, engaged `100.0%`.
  - `bench` (5k company profiles, 3,600 t): mean_targets `496.8` (peak `851`), mean_in_reach `240.3`, windups `39,114` (`r0` 12,351 / `r1..active` 26,763 / `rear` 0), hits `22,334`, blocks `5,086` (`18.5%`), misses `11,374`, mean_scatter `10.9%`, mean_lag `0.35 m`, contact `67.81 s`.
  - `coop` (5,040 company profiles, 3,600 t): mean_targets `286.0`, mean_in_reach `218.4`, windups `46,060` (`r0` 19,822 / `active` 19,927 / `rear` 6,311 self-defense), hits `26,970`, blocks `5,081` (`15.9%`), misses `13,232`, mean_scatter `0.3%`, mean_lag `0.04 m`, contact `31.40 s`.
  - `spectate` (150 `professional_line`, 1,200 t): mean_targets `58.9`, mean_in_reach `50.9`, windups `2,948` (`r0` 1,616 / `r1` 1,160 / `rear` 172), hits `1,887`, blocks `430` (`18.6%`), misses `591`, mean_contact `33.30 s`, engaged `87.1%`.
- Net & melee benchmarks on `636d2e4`: `bench:net` `eight` snapshot mean `0.479` / worst 1 s `0.774 Mbit/s` <= `3.0 Mbit/s` (0 inexact, 0 unusable, 0 starved; 3-seed pooled 324 orders p50 `186.0 ms`, p99 `246.0 ms` <= `250 ms`, 1 packet-loss sample at `261.0 ms`; `lockstep` 0 stalls, 0 desyncs / 273 digests); `bench:melee` 5-seed pooled 0 clicks/held > 33 ms, 0 defence > 200 ms (`64` stopped, `288` hit).
- Sustained 5k mass-wheel wire stress (`bench-net --model wheel --seconds 10`, `636d2e4`): single-tick controlled 5k delta (prefixed, MTU 1,200 B): steady `831 B`, constant-velocity moving control `4,935 B`, moving+wheel `13,950 B`, pure incremental facing `9,015 B` (`max_datagram 1,192 B`); sustained 10 s moving + ~30 deg/s wheeling + melee (20 Hz, 100 ms RTT, 20 ms jitter, 1% loss, UDP/IP + prefix headers): mean `0.839 Mbit/s`, worst 1 s window `1.166 Mbit/s` <= `3.0 Mbit/s`, `987` sent / `9` lost, max prefixed datagram `1,200 / 1,200 B`, `0` inexact, `0` unusable, `0` starved.
- Visual showcase & benchmark report published on dert: http://10.11.1.21:8766/_/s/w4xyndwz4l (folder: http://10.11.1.21:8766/_/s/4ew5qb7bvk, shelf gpc21:/opt/coding/share/horse-and-sword/combat-brains).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
