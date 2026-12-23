---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-23
success_criteria:
  - Layer 3 Tactical Commander coordinates synchronized order-preserving line advances, footprint-safe multi-leg cavalry envelopment (ClearWing -> PassWing -> FlankStrike), flank screening, and distressed-ally reserve reinforcement (including co-op players) using only save-safe persisted world state and content/battle/ai.json values
  - Layer 3 -> Layer 2 targeting seam (orders::Aim.Engage { target } + persisted assigned_enemy) respects physical blocking contact > assigned_enemy > hysteretic nearest, and players can issue targeted Engage orders over wire v13 (zero extra bytes) via client controls (G key, banner/unit pick, crimson tracking marker)
  - Room seat handoff clears stale AI task plans on ownership change without clobbering last orders, and atomic Save v13 (including ai::put/get/digest and EditedContent reconciliation) passes save:resume and 1t==4t determinism
  - All static checks, smoke tests, battle/net benchmarks (including dedicated tactical_flank showcase scenario), and matched before/after visual verification on dert pass within budgets
---

# slice/s-tactical-brain

## Purpose
Replace the M1 placeholder tactical AI (`core/battle/ai.pmr`) with a save-safe, content-driven Layer 3 Tactical / Side Commander Brain (coordinated order-preserving line advances, footprint-safe multi-leg cavalry envelopment, flank screening, and distressed-ally reserve reinforcement including co-op players), build the Layer 3 → Layer 2 target-directed `Engage` seam with physical blocking contact precedence, and expose player targeted `Engage` orders on the wire (v13) and client controls.

## Scope
In:
- Shared pure OBB geometry (`core/battle/geometry.pmr`) used by Layer 2 (`company.pmr`) and Layer 3 (`ai.pmr`).
- Layer 3 → Layer 2 targeting seam (`orders::Aim.Engage { target: int }`, `orders::ANY_ENEMY`, `world::Formation.assigned_enemy`, Layer 2 precedence: physical blocking front contact > valid live `assigned_enemy` > hysteretic nearest).
- Expanded `content/battle/ai.json` (`assail`, `stand`, `envelop`) with zero hardcoded magic numbers in `ai.pmr` and fail-closed validation in `core/battle/content.pmr`.
- Complete 6-phase deterministic Layer 3 Tactical Commander in `core/battle/ai.pmr` (save-safe `build_tactical_snaps`, `body_box` vs `target_box`, bounded `BattleFrame`, pure distress, global `ScreenFlank`/`ReserveReinforce`/`commit_loss`/`FlankStage(ClearWing -> PassWing) -> FlankStrike`/`AdvanceLine`/`HoldLine`, wheel-aware stall detection, anchor-coordinate `March` arrival and `give` deadband bypasses).
- Player `Engage` on wire (`uplink::OrderKind.Engage`, `handshake::VERSION` `12 -> 13`, zero extra bytes per order) and client controls (`G` key in `controls.json`/`card.json`, 3D enemy banner/unit pick with nearest fallback, crimson tracking flag marker in `marks.json`/`marks.pmr`/`served.pmr`).
- Immediate room seat handoff (`ai::on_seat_handoff` on actual `take_seat`/`free_seat` ownership change) and atomic Save v13 (`core/save/header.pmr`, `battle.pmr`, `host.pmr`, `ai::put/get/digest`, `EditedContent` reconciliation, `bench/save-resume` `ai::digest`).
- Dedicated `tactical_flank.json` showcase scenario (`480 x 440 m`, 128 m open flank corridors), comprehensive pure/save/host tests, benchmarks, and matched before/after visual evidence on dert.

Out:
- Individual soldier brain changes (`melee.pmr`/`melee.json` — orthogonal to `slice/s-four-aims`).
- Absent player avatar steering (`B-WDA3IJZQTZNOHIOK` second half).
- Multi-phase cavalry withdraw/reform charge cycle (`B-3G3MYWJ3FFC35SHS`) and morale/routing (`B-BSRBWJG3QEZKZD6I`) — hooks kept clean.

## Context & constraints
- Owner sign-off (2026-12-23): Q1:A, Q2:A, Q3:A, Q4:A, Q5:B, Q6:A; reviewed by `openai-codex/gpt-6.3-astra` (`medium`) at `gpc21:/opt/coding/share/horse-and-sword/tactical-brain/plan.md`.
- Keep changes completely orthogonal to `slice/s-four-aims` (`melee.json`/`melee.pmr`).
- Save v13 and handshake v13 introduced atomically; `ai::decide` reads only persisted world fields (`L-WOHG5J7H6X2YY4HE`) and uses `core/battle/trig` (`L-2WBD3TEPZOA4AU25`).
- All budgets in `PILLARS.md` hold (`<= 8.0 ms` sim p99 at 5k, `<= 3.0 Mbit/s` per player, `<= 1,200 B` datagram, `<= 250 ms` order delay, `0` lockstep desyncs, `1t == 4t`, `save:resume` bit-identical).

## Next
Owner review of matched visual evidence (`http://10.11.1.21:8766/_/s/unsoe2cjzm`) and optional follow-up Opus re-review before PR / merge and finalize.

## Evidence
- **Branch & commits** (`tactical-brain` rebased cleanly onto `origin/main` `7841e1d`):
  - `3aef4d6` Shared OBB geometry (`core/battle/geometry.pmr`), `orders::Aim.Engage { target }`, `assigned_enemy`, Layer 2 blocking-contact precedence, 36-field `Doctrine` schema + fail-closed validation, `content/battle/ai.json`.
  - `6d0876e` Layer 3 Tactical Commander (`core/battle/ai.pmr`) + immediate seat handoff (`core/net/room.pmr`).
  - `9df673d` Player `Engage` wire v13 (zero extra bytes), `G` key binding, 3D banner/unit picking, crimson tracking flag.
  - `a04d171` Atomic Save v13 (`header.pmr`, `battle.pmr`, `host.pmr`, `ai::put/get/digest`, `EditedContent` reconciliation, `bench/save-resume`).
  - `20b0fa4` Pure `core/battle/ai_test.pmr`, exact L2 capsule-vs-OBB clearance, seat handoff tests.
  - `c1d90e7` Dedicated `content/battle/scenarios/tactical_flank.json` (`480 x 440 m`, 128 m corridors) + render setup.
  - `855d373` Resolved all `claude-opus-5-6` (`xhigh`) review findings (B1 line-vs-line monotonic pairing + non-overlapping spacing; M1 `ScreenFlank` self-contact transition + D4 combat guard; M2 `ReserveReinforce` engage latch; M3 `EngageSector` close-flanker retargeting; M4 close-deployment start clearance, 6 m re-val hysteresis, stall carry-over; Minors 1–5; Nits 1–2).
  - `ac1c46f` Tightened `arrive_tol_m`/`line_sync_lead_m` to `6.0 m` (`line_sync_resume_m: 2.5 m`) with `>= 16 m` lookahead horizon and routed `compute_screen_order` cleanly around friendly wing infantry.
- **Verification at `ac1c46f` (on `gpc21`, `Linux 6.12.118+deb13-amd64`, load 37–43)**:
  - `mise run check`: 118 core + 84 client + 1 dev passed, 0 warnings, `pomar fmt`, `reuse`, `dp check` green.
  - `mise run smoke`: all 7 render gates (including stationary `strike_apart`), live server join, `smoke-resume` key rejoin green (`264.12 s`).
  - `mise run net:hash`: `1t == 4t` exact hash `0xf8aaa26a98eced8c` (`1,200` ticks).
  - `mise run save:resume`: `300/300` ticks match (`0x9fa6b52acdf629f`); `room-1.save == room-4.save` bit-identical (`sha256: 2d5134d81fab18740e74262dcd99d5e0c32c7bd88ac4c635941e0289e1a4849f`).
  - `mise run bench:battle`: `crush` 1t/4t p99 `6.377` / `6.039 ms` (`within` 8.0 ms), `bench` `1.971` / `4.952 ms`, `coop` `1.876` / `4.023 ms` (`command` p99 `0.080` / `0.084 ms`, scatter `1.1%`, lag `0.04 m`), hosted `coop` `2.332 ms`.
  - `bench-battle` `tactical_flank` 1t/4t: p99 `1.164` / `2.687 ms`, `command` p99 `0.054` / `0.051 ms`, `13/14` contact, scatter `5.0%`, lag `0.12 m`.
  - `bench-battle` `stress128` (128 formations, 5,120 agents): tick p99 `2.880 ms`, `command` p99 `0.705 ms` (worst `0.880 ms`).
  - `mise run bench:net` + extended 60 s: `snapshot` mean `0.464` / `0.479 Mbit/s`, worst second `0.774 Mbit/s` (vs `3.0`), orders `108/108` p99 `235.0 ms` (`0` late vs `250 ms`); `lockstep` `0.038 Mbit/s`, `0` stalls, `0` desyncs across `273` / `413` digests.
- **Dert artifacts**:
  - Evidence & matched before/after visuals: `http://10.11.1.21:8766/_/s/unsoe2cjzm` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/evidence.md`)
  - Independent `claude-opus-5-6` (`xhigh`) review: `http://10.11.1.21:8766/_/s/26oc37jfto` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/opus-xhigh-review.md`)
  - Approved plan: `http://10.11.1.21:8766/_/s/dbpm5teovx` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/plan.md`)

## Harvest
- [ ] backlog: Update `B-WDA3IJZQTZNOHIOK` at finalize to note player `Engage` orders are shipped in `slice/s-tactical-brain`; only absent player avatar steering remains open.
- [ ] learning: Match `line_sync_lead_m` to actual inter-unit speed drift over scenario approach distances (a `16 m` threshold never fired on `coop`'s `11 m` drift; `6 m` with a `>= 16 m` lookahead horizon keeps lines dressed at `~2.2 m` without waypoint braking).
- [ ] learning: Route screening/flank intercept orders through `geometry::segment_clears_box` against friendly wing infantry so defending cavalry swings outside its wing instead of cutting across friendly rear corners.
