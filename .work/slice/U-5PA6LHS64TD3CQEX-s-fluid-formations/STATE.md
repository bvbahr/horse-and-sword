---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-24
success_criteria:
  - Move orders can reshape a formation's frontage/depth dimensions cleanly (both for player orders and AI orders)
  - Short lateral moves let individual soldiers turn in place and shift the formation sideways without an unnecessary full-formation pivot-and-march
  - Reduced formations pack/compact soldiers to close gaps across ranks and files rather than holding hollow footprints
  - Partial contact spurs the full formation to advance/wrap into melee contact so idle rear/flank soldiers join the fight rather than standing idle
  - Determinism (1t == 4t), Save/Resume compatibility, and battle sim tick budgets remain intact
  - Reproduce and eliminate AI formation dual-threat heading oscillation (B-LYGJ6CQ735NQJDZE) with a deterministic core/battle regression test
---

# slice/s-fluid-formations

## Purpose
Make formations fluid and responsive: reshapeable frontage/depth on move orders, turn-in-place lateral shifts for short sideways moves, cross-file casualty compaction, Rome TW-style full-formation contact wrap, and eliminating AI dual-threat heading oscillation (`B-LYGJ6CQ735NQJDZE`).

## Scope
In:
- Root-cause fix + regression tests for AI dual-threat heading oscillation (`B-LYGJ6CQ735NQJDZE`) across Layer 2 (`core/battle/company.pmr`) and Layer 3 (`core/battle/ai.pmr`)
- Dynamic per-formation frontage/depth reshaping & target facing on move orders (`core/battle/world.pmr`, `orders.pmr`, `company.pmr`, `ai.pmr`, Wire v18 in `core/net/`, Save v18 in `core/save/`, and player hold-drag / `[`-`]` hotkey UX + minimal preview marks + controls card in `client/` & `content/render/`)
- Turn-in-place lateral shift kinematics for short sideways moves (`company.pmr`, `sim.pmr`)
- Cross-file casualty gap compaction & width contraction (`company.pmr`)
- Rome: Total War–style full-formation contact wrap & clean disengagement (`company.pmr`, `sim.pmr`, `geometry.pmr`, `content/battle/companies.json`)
- Full determinism (`1t == 4t`), Save v18 resume parity, `deb15.lan` performance verification, and visual evidence on dert

Out:
- Mechanical repo-wide rename of legacy `company.pmr` / `companies.json` (`B-ANLBFXKR73JX2DYI`; all new symbols/docs/comments use `Formation`)
- Layer 1 individual combat soldier brains (`B-BRJRCT7LUADWGP3N`, queued next after this slice)
- Army Commander Slice 2 (`B-553ORL46FD3FI3UG`, queued after soldier brains)
- Irregular / noisy spacing for rabble (`B-BWYM6DQX2K57FOVC`)

## Context & constraints
- Cornerstones: `D-4V36OLH2HLC3LFL4` (players are fighting avatars who give orders), `D-56PH74KVVMEHJP6V` (co-op only), `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms), `D-Y2CTB5SOQUWWXMAL` (host sessions with save/resume).
- Key prior decisions/learnings: `D-4K6OTUXIADVHFZEC` (orders under crosshair while mouse looks, held key frees cursor), `D-L4D3JETRYKL32WPX` (minimal synthetic markers), `D-W7372W4XQZPDEO6G` (Army Commander `PlanIntent` & separated strength assessment), `L-WOHG5J7H6X2YY4HE` (saves hold only state the next tick reads before any phase writes it), `L-5VE4ZPVFYXVXSS47` (compare final saves byte for byte).
- Empirically reproduced `B-LYGJ6CQ735NQJDZE` on `army_personas` (`east-spear-south` oscillating ±22.8° every 5.0 s between `west-sword-south` and `west-spear-south`) and `coop` (`west-5` / `east-5` oscillating ±18–23° every 4–6 s).
- Owner locked in `1:a, 2:a, 3:a, 4:a, 5:a`; Astra 6.3 (`high`) design review completed (`http://10.11.1.21:8766/_/s/kku7in4u3o`) and all Critical/High/Medium findings incorporated into `DESIGN.md` and `PLAN.md`.

### Origin
Combines two owner-queued backlog items:
- `B-O67ENFMRSE4R4ODY` Fluid formations: reshaping, lateral shift, gap compaction, and full-contact wrap
- `B-LYGJ6CQ735NQJDZE` Prevent AI formation heading oscillation between two nearby enemy formations

## Next
Execute Phase 7: re-run 2,700-tick oscillation probe, extend `bench/net-hash`, `bench/save-resume`, and `runner_test.pmr`, inspect trajectories & refresh `bench/sim-checkpoints.json`, run paired `deb15.lan` verification, capture visual evidence on dert, run focused Astra 6.3 (`high`) implementation review, clean up scratch/herder artifacts, and open PR.

## Evidence
- Empirical oscillation reproducer run on `main` (`cb33377`): captured exact ±22.8° 5.0 s pendulum oscillation on `army_personas` `east-spear-south` (`f=9`) and ±18–23° oscillation on `coop` `west-5` / `east-5`, isolating the rotating-OBB `frontage_clearance` feedback loop and zero-margin `urgent_flank` threshold.
- Astra 6.3 (`high`) pre-implementation architectural review archived on dert: `http://10.11.1.21:8766/_/s/kku7in4u3o`.

## Harvest
- [ ] backlog: drop `B-LYGJ6CQ735NQJDZE` on finalize (`B-O67ENFMRSE4R4ODY` promoted into this slice)
- [ ] decision: heading-independent threat distance (`centroid_dist - sqrt(enemy.half_w * enemy.half_d)`) separated from OBB `frontage_clearance` for physical contact
- [ ] decision: fluid formation kinematics (reshapeable `columns`, latched `MarchMode.Lateral` turn-in-place shift, complete-rank cross-file compaction, and discipline-scaled contact wrap + clean withdrawal)
