# Implementation Plan — `slice/s-army-commander-2`

Structured as **always-green vertical commits** (`M6`): every commit compiles cleanly and passes `mise run check` with zero warnings, zero out-of-bounds enum arrays, and zero unserialized live state.

## Step 0 — Design Review & Owner Alignment (Complete)
- [x] Run read-only `gpt-6.3-astra` (`high`) architectural review of `DESIGN.md` and `PLAN.md` via `agent-herder`.
- [x] Revise `DESIGN.md`, `PLAN.md`, and `STATE.md` to resolve all findings (`C1`–`C6`, `H1`–`H11`, `M1`–`M8`).
- [x] Publish consolidated `Q1`–`Q9` owner decision sheet + archived Astra review on `dert` shelf (committed & pushed) and collect owner answers.
- [x] Apply owner answers (`Q1`–`Q9` all recommended options confirmed), rebase/merge latest `origin/main` (Save v21 -> v22), update `DESIGN.md` / `STATE.md`, and transition unit to `execute`.

## Step 1 — Vertical Plumbing Commit: Schema, Pure `orders::predict_march_mode`, Exhaustive Switches & Save v22 Skeleton
- [x] Expose pure `orders::predict_march_mode(...)` in `core/battle/orders.pmr` (shared with `decide_march_mode`; zero wire/behavior change) + differential unit tests against `orders::apply` (including `brawl`, post-reshape columns, wheel deadzone, boundary distance).
- [x] Append `PlanKind.RefusedFlank` and `PlanKind.CenterBreakthrough` in `core/battle/content.pmr`, extend `AiExecution`, `AiAssessment`, `PlanSpec`, and `AiPersona` with full fail-closed validation (including fixed-policy guards `dynamic_reserve_share == 0.0`, `opening_variety_margin == 0.0`, and rejection of fixed `default_plan in {RefusedFlank, CenterBreakthrough}`).
- [x] Update `PlanScores` array lengths to `[#enum_count(content::PlanKind)]`, append `Assignment.RefusedWing`, `Task.RefusedHold`, `Task.BreakthroughExploit`, `RepositionState`, `SidePlan.{focus_form, echelon_form, breach_ticks}`, and `Commander.{authored_reserve, effective_reserve}`.
- [x] Update `content/battle/ai.json` (shared via symlinks with `core/net/testdata/{battle,sideways}/ai.json`) and exhaustive enum matches in `bench/battle/main.pmr`.
- [x] Bump `core/save/header.pmr` `VERSION = 21 -> 22`; implement the 6-stage `ai::get` reader/validator/reconciler, pure read-only `project_into_frame` split from `advance_battle_axis`, `ai::put`, and full `ai::digest` coverage for all new persisted fields.
- [x] Add content loader & Save v22 structural/corruption/edited-round-trip tests in `core/battle/content_test.pmr` and `core/save/host_test.pmr`; verify `mise run check` green and commit (`Work: U-CPX3BKL3L5BOLRQY`).

## Step 2 — Frozen Dynamic Reserve Cohort, Zero-Leak Assessment & Co-op Safety
- [x] Move `let is_reserve = reserves[form_idx]` inside `if form.side == side_idx` in `core/battle/ai_assess.pmr` (`M1`); replace enemy `roles` read in Step D5 (`core/battle/ai.pmr`) with `capabilities == Line and not authored_reserve`.
- [x] Implement tick-0 opening-only `freeze_dynamic_reserves` (`w.tick == 0 and not was_active`, reserve-less gate, permanently unseated co-op budget + 2-block autonomous front floor, spearhead-preserving Tier 0/Tier 1 ranking, all-cavalry fallback, `line_start` + `roles` rebuild).
- [x] Implement the persisted one-shot `RepositionState` helper (`NotAttempted -> InTransit -> Done/Aborted`) with `orders::predict_march_mode` and `reposition_threat_margin_m`, wired to optional dynamic-reserve opening step-back (respecting Q2 default).
- [x] Add unit, co-op seat, reversed side-processing-order, and `EditedContent -> re-save -> SameContent` cohort-invariance tests in `core/battle/ai_test.pmr` and `core/save/host_test.pmr`; verify `mise run check` green and commit.

## Step 3 — Layer 4 Extended Assessment, 5-Plan Scoring & Seeded Opening Variety
- [x] Extend `core/battle/ai_assess.pmr` (`SideAssessment`): physical signed wing balance, post-`set_corridors` signed `wing_advantage` (preserving exact `0` symmetry on `preferred_wing` and `preferred_main_wing`, single-corridor bonus applied once), `commandable_front_lines`, `commandable_ready_reserves`, `commandable_any_reserves`, `best_spearhead`, and bounded `center_power_ratio`.
- [x] Extend `core/battle/ai_plan.pmr`: 5-plan `PlanScores.evaluate`, `RefusedFlank` wing hysteresis (preserving seeded symmetric wing choices), `CenterBreakthrough` enter-vs-continue feasibility, `PlanIntent` extensions (`refused_wing`, `refused_wing_share`, `refused_echelon_m`, `spearhead_form`, `breakthrough_column_share`, `breakthrough_exploit_alive`), and pure integer SplitMix64 `choose_opening_plan` + symmetric wing draw (one-shot at `w.tick == 0 and not was_active` only; fixed personas bypass).
- [x] Add comprehensive `core/battle/ai_plan_test.pmr` tests covering all 5 plans, feasibility/degradation, wing hysteresis, boundary-margin sensitivity (`M5`), symmetric vs asymmetric draws, multi-seed variation, and non-resampling across reviews/pivots/reloads; verify `mise run check` green and commit.

## Step 4 — Layer 3 `RefusedFlank`, Pre-Phase-B Refused Mask & Single-Advancer Lane Protection
- [x] Implement pre-Phase-B `refused_mask` (with membership hysteresis) and shared `form_advancing(intent, is_refused)` across Reconciliation, Phase B2, `engage_sector_stays_assigned`, Phase C, and Step D5.
- [x] Implement immediate pre-corridor hard-infeasibility detection (`review_pending = true` before `need_review`) when `RefusedFlank` drops below 2 commandable front lines.
- [x] Extend Step D5 lane solver & order emission to `adv_count >= 1` whenever fixed `Role.Line` neighbours exist (`H1`), keeping pace-wait gated on `adv_count >= 2`.
- [x] Implement `Task.RefusedHold` with the shared one-shot `RepositionState` oblique step-back (with B3 transit stall -> `Aborted`, contact/threat abort, `brawl` Hold fallback, and `BattlePhase.Release` sweep).
- [x] Add tests covering 2v2, 3v2, single advancer between two fixed blocks, `brawl` fallback, anti-kiting across stalls/pivots/casualties, contact non-withdrawal, `Release` sweep, and Save v22 mid-transit resume parity; verify `mise run check` green and commit.

## Step 5 — Layer 3 `CenterBreakthrough`, Centralized Width Resolution & Corridor Parity
- [x] Implement centralized `resolved_columns_for(...)` across ALL order emission paths (`H2`), never widening on contact and never widening casualty-contracted live columns (tested across `orders::apply` + multiple compaction cycles!).
- [x] Implement every-tick `focus_form` & single persisted `echelon_form` maintenance (`on_seat_handoff`, dead spearhead re-election + stale support/latch invalidation, pre-corridor hard-infeasibility trigger).
- [x] Implement directional `assess_breakthrough_lane` (`OccupiedHealthy` / `WeakenedShoulder` / `OpenGap` + `breach_ticks` expiry memory, `C3`).
- [x] Implement Step D2b breakthrough admission over unassigned `Assignment.Reserve` formations regardless of `committed` (`C1`), prospective rear-OBB shadowing with edge-collapse & swept-approach guards (`C2`), and `Task.BreakthroughExploit` waypoint-gated shoulder/gap admission (zero rear-ending!).
- [x] Update corridor projection parity (`project_envelopment_plan` sets `focus_form = -1` / `echelon_form = -1`, `BreakthroughExploit` non-retained, `ReserveHold` B3 stall parity, `H6`).
- [x] Add tests covering deepening + compaction, occupied-center staging without rear-ending, shoulder/gap exploitation, `Release` & `commit_loss` same-tick breakthrough, dead-spearhead-between-ticks Save v22 resume, and corridor projection differential tests; verify `mise run check` and `mise run check:traps` green and commit.

## Step 6 — Adaptive Determinism Fixtures, Showcase Scenarios & Quiet-Host `deb15.lan` Benchmarks
- [ ] Add adaptive deterministic runner / net-hash / save-resume fixtures exercising dynamic reserves, both new plans, and non-zero opening variety (keeping fixed-policy `coop`/`eight` as regression controls, `M7`).
- [ ] Add a reserve-less `--stress-128` benchmark variant covering worst-case opening dynamic reserve allocation (`M7`).
- [ ] Add showcase scenarios under `content/battle/scenarios/` demonstrating reserve-less dynamic reserves, asymmetric `RefusedFlank`, and `CenterBreakthrough`.
- [ ] Build locally, copy artifacts to quiet `ssh deb15.lan`, and run full verification:
  - `net-hash` (fixed + adaptive, 1t == 4t world + `ai::digest`),
  - `save-resume` (Save v22 fixed + adaptive, 1t & 4t),
  - `bench-battle` (shipped + showcase + `--stress-128` + reserve-less `--stress-128`, measuring opening allocation, refused-wing sort, blocked echelon, forced review, and 128-formation `command (tactical)` / `command (review)` p99 separately, `M8`),
  - `bench-net` (zero wire bloat),
  - `bench-trials` (zero drift on fixed-policy calibration trials).
- [ ] Capture visual snapshots & trace summaries and publish evidence report on `dert` shelf (`/opt/coding/share/horse-and-sword/army-commander-2/`).

## Step 7 — Independent Code Review, Remediation & PR
- [ ] Run read-only `gpt-6.3-astra` (`high`) code review on full changeset via `agent-herder`.
- [ ] Fix all Critical/High/Medium findings (skip re-review if only Low/Nits remain per owner rule), re-verify `mise run check` + `deb15.lan` parity, push branch, and open PR against `main`.
