---
phase: initialize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-25
success_criteria:
  - "Initial dynamic reserve allocation (frozen cohort) lets reserve-less AI armies hold back a deliberate operational reserve when their persona calls for it, without breaking immutable line_start casualty accounting, irreversible commitment, co-op seat ownership, or side-processing-order symmetry."
  - "RefusedFlank (bounded lateral-mode oblique echelon + delayed-wing hold) and CenterBreakthrough (deepened central spearhead + controlled second-echelon reserve shadowing and gap exploitation) extend PlanKind cleanly through PlanIntent, Assignment, and Fluid Formations without friendly congestion or contact withdrawal."
  - "Optional deterministic seeded opening variety selects among near-equivalent feasible opening plans once at tick 0 using pure integer domain-separated hashing of (scenario_seed, side_idx), preserving bit-identical 1t == 4t, cross-platform, and save-resume determinism while keeping fixed-policy personas strictly pinned."
  - "Save v21 persists frozen dynamic_reserve membership, extended PlanKind/Assignment/Task variants, and SidePlan focus_form with fail-closed SameContent validation, safe EditedContent reconciliation, zero snapshot/lockstep wire changes, and zero per-tick heap allocations."
  - "mise run check (0 warnings), 1t == 4t net-hash and Save v21 save-resume parity, quiet-host deb15.lan 5,000-agent battle/review/128-formation gates and bench:trials baseline stability, and visual/trace showcase evidence on dert all pass."
---

# slice/s-army-commander-2

## Purpose
Complete Army Commander Slice 2 (Layer 4 operational planning + Layer 3 tactical execution) by adding frozen initial dynamic reserve cohorts, the `RefusedFlank` and `CenterBreakthrough` operational plan families built atop Fluid Formations (`D-R2I3PI5SLS7CJUJK`), and optional deterministic seeded opening variety — all flowing cleanly through `PlanIntent` (`D-W7372W4XQZPDEO6G`) and the shared `orders::Order` channel (`D-4V36OLH2HLC3LFL4`).

## Scope
In:
- `core/battle/content.pmr`, `content/battle/ai.json` (and symlinked `core/net/testdata/{battle,sideways}/ai.json`):
  - Append `PlanKind.RefusedFlank` and `PlanKind.CenterBreakthrough` in fixed deterministic tie-break order.
  - Extend `AiAssessment`, `PlanSpec`, and `AiPersona` with typed, fail-closed validated parameters for dynamic reserve share, `RefusedFlank` echeloning, `CenterBreakthrough` deepening/exploitation, and `opening_variety_margin`.
- `core/battle/ai_assess.pmr`:
  - Extend `SideAssessment` with lateral wing power balance (`wing_asymmetry`, `preferred_main_wing`), central spearhead/power metrics (`center_power_ratio`, `commandable_front_lines`, `commandable_reserves`), strictly reading only public physical/authored state for enemy formations (zero side-processing-order leakage).
- `core/battle/ai_plan.pmr`:
  - Expand `PlanScores` to 5 plans, append `Assignment.RefusedWing`, add `SidePlan.focus_form` (for `CenterBreakthrough` spearhead stability), extend `PlanIntent` with `refused_wing`, `refused_echelon_m`, `spearhead_form`, `breakthrough_column_share`, and `breakthrough_exploit_alive`.
  - Add pure integer SplitMix64 domain-separated `choose_opening_plan` (one-shot on initial activation when `opening_variety_margin > 0.0`, argmax on all subsequent reviews/pivots/degradations).
- `core/battle/ai.pmr`:
  - One-shot frozen dynamic reserve cohort selection (`dynamic_reserve: Array[bool]`, immutable once activated, excluded from opponent reads, respecting co-op seats and front-line safety floor, with optional safe `MarchMode.Lateral` step-back when starting flush in a non-advancing line).
  - `Task.RefusedHold` execution (bounded safe `MarchMode.Lateral` oblique step-back with forward facing when unengaged and clear, hold without kiting, excluded from `sync_pace` advance cohort while kept as fixed lateral neighbour, immediate self-defense engage on contact, release on `BattlePhase.Release`).
  - `CenterBreakthrough` execution (deepened central spearhead lane preserving Step D5 lateral separation, second-echelon reserve shadowing behind spearhead rear OBB, controlled exploitation on center weakening/gap without rear-end traffic jams).
  - Save v21 serialization, fail-closed `SameContent` validation, `EditedContent` reconciliation, and complete `ai::digest` coverage (`core/save/header.pmr` `VERSION = 20 -> 21`).
- `bench/battle/main.pmr`, showcase scenarios under `content/battle/scenarios/`, unit/integration/save tests (`core/battle/ai_plan_test.pmr`, `core/battle/ai_test.pmr`, `core/battle/content_test.pmr`, `core/save/host_test.pmr`), quiet-host `deb15.lan` measurements, and `dert` visual evidence.

Out:
- Pre-battle deployment / auto-placement before tick 0.
- Mid-battle dynamic reserve re-designation or un-committing committed reserves.
- New wire order verbs or wire protocol version bump (reuses existing Fluid Formations `March { columns, has_facing, facing }` / `Hold` / `Engage`).
- Changes to `core/battle/sim.pmr`, `core/battle/company.pmr`, `core/battle/orders.pmr`, `content/battle/brains.json`, or client code.
- Changes to fixed-policy personas (`stand`, `assail`, `envelop`) or `bench/trials` calibration outcomes.

## Context & constraints
- `D-W7372W4XQZPDEO6G`: Layer 4 operational planning communicates strictly through `PlanIntent`, `SidePlan`, and `Assignment`, with separated geometric weighting, casualty headcount, combat power, and AI-commandable resources.
- `D-R2I3PI5SLS7CJUJK`: Fluid Formations (`MarchMode.Lateral`, `has_target_facing`, `columns` reshaping) are shipped and live in `orders.pmr` / `company.pmr`, enabling safe forward-facing oblique echelon steps and spearhead deepening without wire changes.
- `D-4V36OLH2HLC3LFL4` / `D-IXVTAKKSGLMVXCRF` / `D-Y2CTB5SOQUWWXMAL`: shared orders channel, content-driven values with zero hardcoded unit IDs, host-authoritative deterministic save/resume.
- Slice 1 Astra 6.3 architectural review (`/opt/coding/share/horse-and-sword/army-commander/astra-6.3-high-review.md`) explicitly warned about: (1) casualty cohort drift on dynamic reserves, (2) RefusedFlank rearward-facing/kiting hazards, (3) CenterBreakthrough friendly congestion, and (4) resampling instability if opening variety were run after tick 0. All four are addressed by design in `DESIGN.md`.
- All new code, comments, and docs use `Formation` terminology.
- Quiet-host verification runs strictly on `ssh deb15.lan`.

### Origin
Promoted from backlog: B-553ORL46FD3FI3UG Army commander Slice 2: frozen dynamic reserve cohort, RefusedFlank, and opening variety

### Why
Slice 1 of slice/s-army-commander intentionally deferred dynamic mid-battle reserve creation, delayed-wing RefusedFlank repositioning, and optional seeded opening variety per the Astra 6.3 architectural review so the core PlanIntent boundary and three plan families could ship cleanly first. With Fluid Formations and Layer 1 soldier brains now landed, Layer 4 can safely add frozen initial dynamic reserves, oblique RefusedFlank echelons, controlled CenterBreakthrough second-echelon exploitation, and one-shot seeded opening variety.

### Done-when
- All five `success_criteria` verified by tests, `deb15.lan` measurements, Astra 6.3 review, and owner review.

### Notes
Harvested at finalize of slice/s-army-commander (U-IX3BEL3I5IEH7PXV, merged in PR #9 at 5da4cb4).

## Next
Draft `DESIGN.md` and `PLAN.md`, run read-only Astra 6.3 (`high`) design review, incorporate findings, and publish owner decision sheet on `dert` before moving to `execute`.

## Evidence
- Slice initialized from `B-553ORL46FD3FI3UG` in worktree `/scratch/agent2/horse-and-sword/army-commander-2` on `main` (`5ab432f`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
