---
status: accepted
importance: structural
date: 2026-12-24
read_if:
  - you change AI army planning, personas, tactical execution, or ai.json
  - you add troop affinities, formation capabilities, or combat-power evaluation
  - you change AI save state or co-op seat handoff
refs:
  - core/battle/ai_assess.pmr#SideAssessment
  - core/battle/ai_plan.pmr#PlanIntent
  - core/battle/ai_plan.pmr#update_side_plan
  - core/battle/ai.pmr#decide_side
  - content/battle/ai.json
---

# D-W7372W4XQZPDEO6G Army commander plans operations through PlanIntent and separated strength assessment

## Context
Before slice/s-army-commander, each AI side used a flat tactical doctrine without whole-army composition awareness, personas, or phase transitions, and raw headcount stood in for combat strength.

## Decision
Separate Layer 4 whole-army operational planning from Layer 3 tactical execution through an explicit PlanIntent contract and SideAssessment. SideAssessment keeps geometric weighting, casualty headcount, melee-calibrated combat strength (grounded in D-SPIGKMVSQSTISJ23), and AI-commandable resources separate, deriving capabilities from optional troop tactical affinities and physical attributes with zero hardcoded unit IDs. Personas modulate operational plan scoring (Envelopment, DefensiveCounter, DirectAssault), phases (Opening, Clash, Release), and execution thresholds via content in ai.json, while fixed personas preserve combat calibration and smoke invariants. Operational corridor feasibility shares exact pre-D4 transition predicates with tactical reconciliation and Phases B1-B4 so authorized flank wings remain executable.

## Why
Separating assessment, operational intent, and tactical execution keeps content in mod packs (D-IXVTAKKSGLMVXCRF), keeps all AI actions on the shared orders channel (D-4V36OLH2HLC3LFL4), lets the same persona adapt to different armies and different personas fight visibly distinct battles from identical armies, and prevents planner-executor split-brain on review ticks and co-op seat handoffs.

## Consequences
Changes to pre-D4 flank or non-flank retention must stay shared with Layer 4 corridor assessment. Save format v17 persists SidePlan and per-formation Assignment with fail-closed validation and EditedContent reconciliation; future plan families or reserve policies extend content/battle/ai.json and PlanIntent rather than bypassing the boundary.
