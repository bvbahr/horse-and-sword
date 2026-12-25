# Implementation Plan — `slice/s-army-commander-2`

## Step 0 — Design Review & Owner Alignment
- [ ] Run read-only `gpt-6.3-astra` (`high`) architectural review of `DESIGN.md` and `PLAN.md` via `agent-herder`.
- [ ] Address every design finding and publish owner decision sheet on `dert` (keeping shelf committed & pushed).
- [ ] Apply owner answers, update `DESIGN.md` / `STATE.md`, and transition unit to `execute`.

## Step 1 — Extended `ai.json` Schema & Fail-Closed Content Loader
- [ ] Append `PlanKind.RefusedFlank` and `PlanKind.CenterBreakthrough` in `core/battle/content.pmr`.
- [ ] Extend `AiExecution`, `AiAssessment`, `PlanSpec`, and `AiPersona` structs and fail-closed validation in `core/battle/content.pmr` (including fixed-policy guards `dynamic_reserve_share == 0.0` and `opening_variety_margin == 0.0`, and per-plan parameter invariants).
- [ ] Update `content/battle/ai.json` (shared via symlinks with `core/net/testdata/{battle,sideways}/ai.json`) with all 5 plans and calibrated persona parameters.
- [ ] Add negative & positive content loader tests in `core/battle/content_test.pmr`; verify `mise run check` green and commit (`Work: U-CPX3BKL3L5BOLRQY`).

## Step 2 — Layer 4 Assessment, 5-Plan Scoring & Seeded Opening Variety
- [ ] Extend `core/battle/ai_assess.pmr` (`SideAssessment`): wing power shares, `wing_asymmetry`, `preferred_main_wing`, `commandable_front_lines`, `commandable_reserves`, `center_power_ratio`, `best_spearhead`, strictly reading only public physical state for enemy formations.
- [ ] Extend `core/battle/ai_plan.pmr`:
  - 5-plan `PlanScores.evaluate`, `RefusedFlank` wing hysteresis, `CenterBreakthrough` `focus_form` tracking, `Assignment.RefusedWing`, extended `PlanIntent`.
  - Pure integer SplitMix64 `choose_opening_plan` and symmetric wing tie-breaker (one-shot at `not was_active` only; argmax on all subsequent reviews/pivots/degradations).
- [ ] Expand `core/battle/ai_plan_test.pmr` covering all 5 plans, feasibility/degradation, `RefusedFlank` wing selection & hysteresis, `CenterBreakthrough` spearhead & reserve feasibility, and seeded opening variety determinism/variation/non-resampling; verify `mise run check` green and commit.

## Step 3 — Layer 3 Execution: Frozen Dynamic Reserves, `RefusedFlank` & `CenterBreakthrough`
- [ ] Update `core/battle/ai.pmr`:
  - Separate `authored_reserve` and persisted `dynamic_reserve`, implement one-shot `freeze_dynamic_reserves` on first activation (respecting co-op seats, front-line safety floor, geometry-first ranking, and zero opponent leakage in Step D5 `enemy_indices`), plus bounded `MarchMode.Lateral` step-back for flush non-advancing dynamic reserves.
  - Add `Task.RefusedHold` with bounded non-kiting `MarchMode.Lateral` oblique step-back, fixed-neighbour preservation in Step D5, self-defense contact conversion, and `BattlePhase.Release` sweep.
  - Implement `CenterBreakthrough` spearhead deepening (`columns`), rear-OBB second-echelon shadowing, and controlled gap/weakened-center exploitation without friendly congestion (sharing retention predicates with corridor assessment).
  - Update `on_seat_handoff` to clear `side_plan.focus_form` when the spearhead is taken by a player seat.
- [ ] Update `bench/battle/main.pmr` plan/assignment trace printers for the 5 plans and `RefusedHold`.
- [ ] Verify `mise run check` green and commit.

## Step 4 — Save v21 Serialization, Validation & Comprehensive Regressions
- [ ] Bump `core/save/header.pmr` `VERSION = 20 -> 21`.
- [ ] Extend `ai::put`, `ai::get`, and `ai::digest` for `SidePlan.focus_form`, `dynamic_reserve`, new `PlanKind` / `Assignment` / `Task` variants, fail-closed `SameContent` validation (including mid-tick spearhead death tolerance!), and `EditedContent` reconciliation preserving frozen cohorts.
- [ ] Add comprehensive tests in `core/battle/ai_test.pmr` and `core/save/host_test.pmr`:
  - Frozen dynamic reserve selection, immutable `line_start` / `commit_loss`, co-op seat protection, zero side-processing-order asymmetry, lateral step-back.
  - `RefusedFlank` oblique echelon without kiting, no withdrawal from contact, wing cavalry on main effort only, `Release` sweep.
  - `CenterBreakthrough` spearhead deepening, echelon shadowing, gap exploitation without friendly traffic jam, and graceful degradation when reserves or spearhead fall.
  - Seeded opening variety across seed sweep (different seeds vary near-tied openings; identical seed is bit-identical across 1t/4t and save-resume; fixed personas never vary; subsequent reviews never resample).
  - Save v21 round-trip, corruption, mid-echelon/mid-breakthrough/dead-spearhead-between-ticks resume parity, `EditedContent` frozen-cohort invariance, and full `ai::digest` coverage.
- [ ] Verify `mise run check` and `mise run check:traps` green; commit.

## Step 5 — Showcase Scenarios, Quiet-Host `deb15.lan` Benchmarks & Visual Evidence
- [ ] Add/verify showcase scenarios demonstrating reserve-less dynamic reserve cohorts, asymmetric `RefusedFlank`, heavy-center `CenterBreakthrough`, and seeded opening variety under `content/battle/scenarios/`.
- [ ] Run full quiet-host verification on `ssh deb15.lan`:
  - `net-hash` (1t == 4t world + `ai::digest`),
  - `save-resume` (Save v21 1t & 4t),
  - `bench-battle` (all shipped + new showcase scenarios + `--stress-128`, checking `command (tactical)` and `command (review)` p99 and 1t == 4t parity),
  - `bench-net` (confirm zero wire bloat),
  - `bench-trials` (confirm zero drift on fixed-policy calibration trials!).
- [ ] Capture visual snapshots & trace summaries and publish evidence report on `dert` shelf (`/opt/coding/share/horse-and-sword/army-commander-2/`).

## Step 6 — Independent Code Review, Remediation & PR
- [ ] Run read-only `gpt-6.3-astra` (`high`) code review on full changeset via `agent-herder`.
- [ ] Fix all Critical/High/Medium findings (skip re-review if only Low/Nits remain per owner rule), re-verify `mise run check` + `deb15.lan` parity, push branch, and open PR against `main`.
