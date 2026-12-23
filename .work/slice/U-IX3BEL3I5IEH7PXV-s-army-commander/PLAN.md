# Implementation Plan — `slice/s-army-commander`

## Increment 1 — Stabilize Tactical Executor (`B-MEKQ62E4D6LOJY55`)
- Add mirrored rear `ScreenFlank` bypass leg with explicit completed-sideways latch (`FormationPlan` or stage state) when a stationary threat parks behind an open wing.
- Move inline ratios (`stall_timeout_ticks / 2`, `2.0 * reinforce_gap_m`) into content (`line_lag_stall_share`, `reinforce_infantry_bonus_m`).
- Tighten loader checks (`flank_plan_slack_m + flank_reval_relax_m >= arrive_tol_m`, cadence-aware `line_sync_horizon_m`).
- Restore progress anchor alongside `stall_ticks` on flank stall carry-over; refresh stale `ai_test.pmr` horizon fixture & `arrival_distance` comment.
- Add regression tests for rear-wing screen bypass, loader checks, and flank progress anchor.
- Gate: `mise run check` green; commit coherently.

## Increment 2 — Unified `ai.json` Schema, Troop Affinities & Fail-Closed Loader
- Refactor `content/battle/ai.json`, `core/net/testdata/battle/ai.json`, and `core/net/testdata/sideways/ai.json` into `execution` + `assessment` + `plans` + `personas`.
- Add optional `"affinity"` (`neutral` | `anvil` | `shock` | `mobile`) on `Troop` in `content/battle/units.json` and `core/battle/content.pmr`.
- Update `core/battle/content.pmr` to load and cross-validate every `(execution, plan, persona)` tuple fail-closed; update `core/battle/content_test.pmr`.
- Gate: `mise run check` green; commit coherently.

## Increment 3 — Composition Assessment (`core/battle/ai_assess.pmr`) & Army Planner (`core/battle/ai_plan.pmr`)
- Implement `core/battle/ai_assess.pmr`: `melee::taken`-grounded unit strength ratings, separated geometric weight / casualty headcount / combat strength / commandable resources, save-safe physical contact predicate, wing/corridor assessment.
- Implement `core/battle/ai_plan.pmr`: `SidePlan`, `BattlePhase`, `PlanKind`, `WingMode`, `Assignment`, `PlanIntent`, deterministic argmax scoring, hard infeasibility degradation, soft pivot hysteresis, and selective task reconciliation.
- Keep zero per-tick heap allocations (all scratch preallocated in `Commander.make`).
- Gate: unit tests in `core/battle/ai_test.pmr` + `mise run check` green; commit coherently.

## Increment 4 — Tactical Executor Integration, Save v17, Co-op & Benchmarks
- Wire `PlanIntent` into `core/battle/ai.pmr`: separate `sync_pace` from lateral lane deconfliction in Step D5, honor `allow_flank_left/right/stage/strike` (Hammer & Anvil staging vs strike gate), honor `allow_screen`, enforce bounded co-op support (`support_max_dist_m`), flag `review_pending` on actual `on_seat_handoff`.
- Bump Save `VERSION = 17` in `core/save/header.pmr`; extend `ai::put`, `ai::get`, `ai::digest` with fail-closed validation and `EditedContent` reconciliation; update `core/save/host_test.pmr`.
- Add all 11 Astra regression cases + same-persona/different-armies and different-personas/same-army test matrices in `core/battle/ai_test.pmr`.
- Enhance `bench/battle/main.pmr` (separate `command (due)` and `command (review)` latency) and `bench/net-hash/main.pmr` (compare `ai::digest` alongside `world::digest`).
- Gate: `mise run check` green; commit coherently.

## Increment 5 — Showcase Scenarios, Calibration, Quiet-Host Measurements & Visuals
- Add persona & composition showcase scenarios under `content/battle/scenarios/` (e.g., `army_personas.json`, `army_asymmetric.json`) and calibrate `assessment` power model against `bench:trials` on `deb15.lan`.
- Run full verification suite on `deb15.lan`: `net:hash`, `save:resume`, `bench:battle` (including review-tick latency and 128-formation stress), `bench:net`, `bench:trials`; run `mise run smoke` and `mise run check` on `gpc21`.
- Capture matched visual + diagnostic battle evidence and publish to `dert` shelf (`/opt/coding/share/horse-and-sword/army-commander/`).

## Increment 6 — Independent Review, Fixes & PR
- Run an independent `agent-herder` review on the full changeset, address findings, re-verify, and open PR on GitHub.
