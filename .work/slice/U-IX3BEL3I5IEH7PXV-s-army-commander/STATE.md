---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-23
success_criteria:
  - 'B-MEKQ62E4D6LOJY55 cleanup complete: mirrored rear ScreenFlank bypass with completed-sideways latch, content-driven stall/reinforce factors, tighter loader checks, and flank stall anchor carry-over'
  - 'Content schema in ai.json separates shared execution tuning, melee::taken-grounded assessment parameters, three operational plan families (envelopment, defensive_counter, direct_assault), and personas (three adaptive: cautious_castellan, calculating_marshal, audacious_warlord; plus fixed stand/assail/envelop), validated fail-closed across all resolved combinations'
  - Composition assessment separates geometric weighting, casualty headcount, melee::taken-calibrated combat strength, and AI-commandable resources, using optional troop tactical affinities and derived physical eligibility without hardcoded unit IDs
  - Same adaptive persona selects different feasible plans for materially different army compositions or flank geometry, and different personas execute visibly distinct battles from identical armies, with coherent degradation on manoeuvre failure
  - Save v17 persists full SidePlan and per-formation Assignment state with fail-closed validation, EditedContent reconciliation, co-op seat handoff invariants, and bounded support for player-owned formations
  - mise run check and smoke pass on gpc21; deb15.lan net:hash (world + AI digest), save:resume, bench:trials calibration, bench:battle (with separate review-tick latency and 128-formation stress), and bench:net hold within gates; visual and diagnostic evidence published on dert
---

# slice/s-army-commander

## Purpose
Add a composition-aware, persona-driven whole-army planning and execution brain above the Layer 3 tactical executor, plus `B-MEKQ62E4D6LOJY55` executor polish.

## Scope
In:
- `B-MEKQ62E4D6LOJY55` tactical executor cleanup in `core/battle/ai.pmr`, `core/battle/content.pmr`, `core/battle/ai_test.pmr`.
- Unified `ai.json` schema (`execution`, `assessment`, `plans`, `personas`) migrated across `content/battle/ai.json` and `core/net/testdata/{battle,sideways}/ai.json`.
- Optional troop-level tactical affinity (`neutral`, `anvil`, `shock`, `mobile`) on `Troop` in `content/battle/units.json` and `core/battle/content.pmr`.
- New modules `core/battle/ai_assess.pmr` (composition & strength assessment) and `core/battle/ai_plan.pmr` (whole-army planner, 3 operational plan families, 3 phases, `PlanIntent` contract).
- Tactical executor integration in `core/battle/ai.pmr`, Save v17 (`core/save/header.pmr`, `ai::put`/`ai::get`/`ai::digest`), co-op seat handoff and bounded player-support invariants.
- Verification enhancements (`bench/battle/main.pmr` review-tick latency, `bench/net-hash/main.pmr` AI digest check) and showcase scenarios for persona & composition contrast.

Out:
- Pre-battle deployment / auto-placement before tick 0 (deferred).
- Dynamic mid-battle reserve cohort creation / reassignment (Slice 1 keeps authored reserve membership and makes commitment timing & employment dynamic; frozen initial dynamic reserve cohort deferred).
- Full Refused-Flank repositioning, massed Center-Breakthrough echelon passage, order vocabulary expansion (`March`/`Hold`/`Engage` unchanged), generic competence noise, and seeded non-argmax plan variety (all deferred per Astra 6.3 high review).
- Mechanical rename of existing `core/battle/company.pmr` / `content/battle/companies.json` (tracked in its own backlog item to avoid churning ~25 files across in-flight `m2-readable-melee` slices; all new code/docs/schema use `Formation`).

## Context & constraints
- Reviewed by `openai-codex/gpt-6.3-astra` at `high` (`http://10.11.1.21:8766/_/s/6gxtbsjyby`); owner approved Astra's tightened Slice 1 scope and `Formation` terminology on 2026-12-23.
- Base commit `07042bd` on `main` already bumped `core/save/header.pmr` to Save `VERSION = 16` (`s-four-aims`); this slice bumps to Save `VERSION = 17`.
- `D-4V36OLH2HLC3LFL4` (same `orders::Order` channel as players), `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms, zero hardcoded unit IDs), `D-Y2CTB5SOQUWWXMAL` (host-authoritative deterministic save/resume), `D-SPIGKMVSQSTISJ23` (non-linear `melee::taken` armour subtraction).
- `bench/trials` uses `coop` (`stand` vs `assail`); fixed-policy personas preserve troop-worth calibration integrity and `strike_apart` stationary smoke behavior.
- Quiet performance & determinism measurements run on `ssh deb15.lan`; `mise run smoke` and `mise run check` run on `gpc21`.

## Next
Complete Step 1 (`B-MEKQ62E4D6LOJY55` tactical executor cleanup + regression tests) before refactoring `ai.json` and adding `ai_assess.pmr` / `ai_plan.pmr`.

## Evidence
- Astra 6.3 (`high`) architectural review archived at `http://10.11.1.21:8766/_/s/6gxtbsjyby` (proposal at `http://10.11.1.21:8766/_/s/4am6ow63hw`).

## Harvest
- [ ] backlog: close B-MEKQ62E4D6LOJY55 once cleanup lands and passes review
- [ ] decision: record Army Commander Brain architecture (PlanIntent boundary, separated strength/geometry, hybrid affinities, 3 plans x 3 adaptive personas)
- [ ] backlog: follow-up slice for initial dynamic reserve allocation (frozen cohort), delayed-wing RefusedFlank, and optional opening variety
