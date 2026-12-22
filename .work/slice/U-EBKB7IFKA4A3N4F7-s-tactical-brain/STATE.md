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
Implement Increment 1: extract `core/battle/geometry.pmr`, expand `content/battle/ai.json` + validation, and add `orders::Aim.Engage { target }` + `assigned_enemy` + Layer 2 physical-contact-first precedence in `company.pmr`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
