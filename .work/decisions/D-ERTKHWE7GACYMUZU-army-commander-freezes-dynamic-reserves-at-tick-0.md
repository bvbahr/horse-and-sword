---
status: accepted
importance: structural
date: 2026-12-25
read_if:
  - you change AI reserve cohorts, RefusedFlank, CenterBreakthrough, or opening variety
  - you change AI rearward repositioning, orders::predict_march_mode, or Save v22 AI state
  - you tune adaptive personas or plan parameters in ai.json
refs:
  - core/battle/orders.pmr#predict_march_mode
  - core/battle/ai.pmr#freeze_dynamic_reserves
  - core/battle/ai.pmr#RepositionState
  - core/battle/ai.pmr#resolved_columns_for
  - core/battle/ai.pmr#assess_breakthrough_lane
  - core/battle/ai_plan.pmr#choose_opening_plan
  - content/battle/ai.json
---

# D-ERTKHWE7GACYMUZU Army commander freezes dynamic reserves at tick 0 and gates rearward echeloning on one-shot lateral shifts

## Context
Army Commander Slice 1 (D-W7372W4XQZPDEO6G) relied strictly on scenario-authored reserve flags and supported three operational plans (Envelopment, DefensiveCounter, DirectAssault). Reserve-less armies had no operational reserve under methodical personas, and adding oblique RefusedFlank or deep CenterBreakthrough execution risked kiting, friendly congestion, broken casualty accounting, or save-restore drift.

## Decision
Extend Layer 4 and Layer 3 atop PlanIntent (D-W7372W4XQZPDEO6G) and Fluid Formations (D-R2I3PI5SLS7CJUJK) with four invariants. First, adaptive reserve-less armies freeze an effective_reserve cohort once at tick 0 from permanently unseated formations (preserving a two-block autonomous front floor and spearhead geometry), stored separately from immutable authored_reserve, never read for opposing sides during assessment or D5 pairing, and preserved across EditedContent reloads. Second, rearward echeloning for RefusedFlank and optional dynamic-reserve step-back uses a persisted once-per-battle RepositionState latch verified by shared orders::predict_march_mode (holding whenever Lateral mode is unavailable) plus a 1 Hz closing-speed threat margin. Third, CenterBreakthrough uses centralized width-preserving deepening (resolved_columns_for), a directional center-lane query with breach memory, and a single persisted echelon_form gated by prospective rear-OBB and shoulder/gap clearance under Task.BreakthroughExploit. Fourth, optional seeded opening variety runs once at tick 0 via pure integer SplitMix64 mixing on adaptive personas only, shipping at zero margin until calibrated.

## Why
Separating effective_reserve from authored_reserve keeps line_start casualty accounting immutable, preserves side-processing-order symmetry, protects co-op late-joiners from leaving the AI with only reserves, and guarantees EditedContent -> re-save -> SameContent invariance. Sharing orders::predict_march_mode and latching RepositionState once per battle prevents exposed-flank wheel turns and repeated kiting without touching wire formats or Layer 2 simulation. Centralizing width resolution and gating second-echelon exploitation on verified clearance avoids widening casualty-compacted formations or wedging reserves behind the spearhead.

## Consequences
Save v22 persists effective_reserve, RepositionState, and SidePlan focus/echelon/breach state through a six-stage reader and pure read-only frame projection (project_into_frame). Future changes to orders::apply march-mode selection must stay shared with predict_march_mode, fixed-policy personas remain pinned with zero dynamic reserve share and zero opening variety, and all new AI code stays on the shared orders channel (D-4V36OLH2HLC3LFL4) with zero per-tick heap allocations.
