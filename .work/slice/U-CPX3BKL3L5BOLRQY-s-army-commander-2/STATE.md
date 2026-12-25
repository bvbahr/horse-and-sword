---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-25
success_criteria:
  - Initial dynamic reserve allocation (frozen effective_reserve cohort at tick 0) lets reserve-less AI armies hold back an operational reserve when their persona calls for it, without breaking immutable line_start casualty accounting, irreversible commitment, permanently unseated co-op seat budgets, side-processing-order symmetry, or EditedContent -> re-save -> SameContent invariance.
  - RefusedFlank (persisted one-shot lateral-mode oblique echelon verified by shared orders::predict_march_mode + single-advancer fixed-neighbour lane protection + pre-Phase-B refused mask) and CenterBreakthrough (centralized width-preserving deepened spearhead + single persisted second echelon + directional center-lane query + verified shoulder/gap admission) extend PlanKind cleanly through PlanIntent and Assignment without friendly congestion or repeated kiting.
  - Optional deterministic seeded opening variety selects among near-equivalent feasible opening plans once at tick 0 using pure integer domain-separated hashing of (scenario_seed, side_idx), preserving bit-identical 1t == 4t, cross-platform, and save-resume determinism while keeping fixed-policy personas strictly pinned.
  - Save v22 persists effective_reserve membership, extended PlanKind/Assignment/Task variants, SidePlan focus_form/echelon_form/breach_ticks, and per-formation RepositionState latches via a 6-stage reader with fail-closed SameContent validation, coherent EditedContent reconciliation, full ai::digest coverage, zero snapshot/lockstep wire changes, and zero per-tick heap allocations.
  - mise run check (0 warnings), check:traps, fixed and adaptive 1t == 4t net-hash and Save v22 save-resume parity, quiet-host deb15.lan 5,000-agent battle/review/128-formation (authored + reserve-less) gates and bench:trials baseline stability, and visual/trace showcase evidence on dert all pass.
---

# slice/s-army-commander-2

## Purpose
Complete Army Commander Slice 2 (Layer 4 operational planning + Layer 3 tactical execution) by adding frozen initial dynamic reserve cohorts, the `RefusedFlank` and `CenterBreakthrough` operational plan families built atop Fluid Formations (`D-R2I3PI5SLS7CJUJK`), and optional deterministic seeded opening variety — all flowing cleanly through `PlanIntent` (`D-W7372W4XQZPDEO6G`) and the shared `orders::Order` channel (`D-4V36OLH2HLC3LFL4`).

## Scope
In:
- `core/battle/orders.pmr`:
  - Expose ONE shared pure read-only helper `predict_march_mode(...)` called by both `decide_march_mode` and Layer 3 repositioning checks (zero wire or simulation behavior change).
- `core/battle/content.pmr`, `content/battle/ai.json` (and symlinked `core/net/testdata/{battle,sideways}/ai.json`):
  - Append `PlanKind.RefusedFlank` and `PlanKind.CenterBreakthrough` in fixed deterministic tie-break order.
  - Extend `AiExecution`, `AiAssessment`, `PlanSpec`, and `AiPersona` with typed, fail-closed validated parameters for dynamic reserve share/caps, one-shot repositioning threat margins, `RefusedFlank` echeloning/hysteresis, `CenterBreakthrough` lane/deepening/exploitation, and `opening_variety_margin` (rejecting fixed-policy defaults naming `RefusedFlank` or `CenterBreakthrough`).
- `core/battle/ai_assess.pmr`:
  - Move `reserves[form_idx]` read strictly inside `if form.side == side_idx` (zero opponent leakage).
  - Extend `SideAssessment` with physical signed wing balance, post-`set_corridors` signed `wing_advantage` (preserving exact `0` symmetry), `commandable_front_lines`, `commandable_ready_reserves`, `commandable_any_reserves`, `best_spearhead`, and bounded `center_power_ratio`.
- `core/battle/ai_plan.pmr`:
  - Expand `PlanScores` to `[#enum_count(PlanKind)]`, append `Assignment.RefusedWing`, add `SidePlan.{focus_form, echelon_form, breach_ticks}`, extend `PlanIntent` with `refused_wing`, `refused_wing_share`, `refused_echelon_m`, `spearhead_form`, `breakthrough_column_share`, and `breakthrough_exploit_alive`.
  - Add pure integer SplitMix64 domain-separated `choose_opening_plan` and symmetric wing tie-breaker (one-shot at `w.tick == 0 and not was_active` only; fixed-policy personas bypass).
- `core/battle/ai.pmr`:
  - Persisted frozen `effective_reserve: Array[bool]` cohort selected once at tick 0 (unseated co-op budget + 2-block autonomous front floor, spearhead-preserving geometry ranking, all-cavalry fallback, zero enemy-role leakage in Step D5).
  - Shared persisted one-shot `RepositionState` (`NotAttempted -> InTransit -> Done/Aborted`) verified via `orders::predict_march_mode` + 1 Hz threat margin + Hold fallback.
  - Pre-Phase-B `refused_mask`, formation-specific `form_advancing`, single-advancer fixed-neighbour lane solver, immediate pre-corridor hard-infeasibility trigger, and `Task.RefusedHold`.
  - Centralized intent-aware width resolver (`resolved_columns_for`), directional `assess_breakthrough_lane` + `breach_ticks` memory, single persisted `echelon_form` shadowing with prospective-footprint/edge-collapse/swept-approach guards, Step D2b `Assignment.Reserve` admission (including `Release`/`commit_loss`), `Task.BreakthroughExploit`, and corridor projection parity.
  - Staged 6-step Save v22 reader/writer/digest (`core/save/header.pmr` `VERSION = 21 -> 22`), pure read-only `project_into_frame` split from `advance_battle_axis`, fail-closed `SameContent` validation, and `EditedContent` cohort-preserving reconciliation.
- `bench/battle/main.pmr`, showcase & adaptive determinism/save-resume/reserve-less-128 fixtures, unit/integration/save tests (`core/battle/orders_test.pmr` or `ai_test.pmr`, `ai_plan_test.pmr`, `content_test.pmr`, `core/save/host_test.pmr`), quiet-host `deb15.lan` measurements, and `dert` visual evidence.

Out:
- Pre-battle deployment / auto-placement before tick 0.
- Mid-battle dynamic reserve re-designation or un-committing committed reserves.
- New wire order verbs or wire protocol version bump (reuses existing Fluid Formations `March { columns, has_facing, facing }` / `Hold` / `Engage`).
- Changes to `core/battle/sim.pmr`, `core/battle/company.pmr`, `content/battle/brains.json`, or client code.
- Changes to fixed-policy personas (`stand`, `assail`, `envelop`) or `bench/trials` calibration outcomes.

## Context & constraints
- `D-W7372W4XQZPDEO6G`: Layer 4 operational planning communicates strictly through `PlanIntent`, `SidePlan`, and `Assignment`, with separated geometric weighting, casualty headcount, combat power, and AI-commandable resources.
- `D-R2I3PI5SLS7CJUJK`: Fluid Formations (`MarchMode.Lateral`, `has_target_facing`, `columns` reshaping) are shipped and live in `orders.pmr` / `company.pmr`.
- `D-4V36OLH2HLC3LFL4` / `D-IXVTAKKSGLMVXCRF` / `D-Y2CTB5SOQUWWXMAL`: shared orders channel, content-driven values with zero hardcoded unit IDs, host-authoritative deterministic save/resume.
- Read-only `gpt-6.3-astra (high)` design review (archived on the dert shelf at `army-commander-2/design-review-astra.md`) surfaced 6 Critical (`C1`–`C6`), 11 High (`H1`–`H11`), and 8 Medium/Low (`M1`–`M8`) findings plus 9 owner design calls (`Q1`–`Q9`); all technical findings are now resolved in `DESIGN.md` and `PLAN.md`.
- All new code, comments, and docs use `Formation` terminology.
- Quiet-host verification runs strictly on `ssh deb15.lan`.

### Origin
Promoted from backlog: B-553ORL46FD3FI3UG Army commander Slice 2: frozen dynamic reserve cohort, RefusedFlank, and opening variety

### Why
Slice 1 of slice/s-army-commander intentionally deferred dynamic reserve creation, delayed-wing RefusedFlank repositioning, and optional seeded opening variety per the Slice 1 Astra 6.3 architectural review so the core PlanIntent boundary and three plan families could ship cleanly first. With Fluid Formations and Layer 1 soldier brains now landed, Layer 4 can safely add frozen initial dynamic reserves, oblique RefusedFlank echelons, controlled CenterBreakthrough second-echelon exploitation, and one-shot seeded opening variety.

### Done-when
- All five `success_criteria` verified by tests, `deb15.lan` measurements, Astra 6.3 review, and owner review.

### Notes
Harvested at finalize of slice/s-army-commander (U-IX3BEL3I5IEH7PXV, merged in PR #9 at 5da4cb4).

## Next
Merged via PR #13 (`776d7d6`); harvested durable records and ready to close `slice/s-army-commander-2`.

## Evidence
- PR #13 (`https://github.com/bvbahr/horse-and-sword/pull/13`) merged to `main` at `776d7d6`.
- Slice initialized from `B-553ORL46FD3FI3UG` in worktree `/scratch/agent2/horse-and-sword/army-commander-2` on `main` (`5ab432f`), synced with `origin/main` (`fe352db`, Pomar `0.1.3`).
- Read-only `gpt-6.3-astra (high)` design review completed and archived on the dert shelf (`army-commander-2/design-review-astra.md`); all `C1`–`C6`, `H1`–`H11`, and `M1`–`M8` findings incorporated into `DESIGN.md` and `PLAN.md`.
- Owner confirmed all 9 design calls (`Q1`–`Q9`, all recommended options) on the `dert` sheet (`army-commander-2/army-commander-2-design.ask.json`, marked `applied`).
- Steps 1–6 implemented in always-green vertical commits (`1e5b829`, `386c4a1`, `e90f8eb`, `11c3f59`, `6218e58`, `cb86897`, `fc3b51b`) and merged with `origin/main` (`56d51da`).
- Independent read-only `gpt-6.3-astra (high)` code review completed and archived (`army-commander-2/code-review-astra.md`, http://10.11.1.21:8766/_/s/yvfu2nsqwb): 0 Critical, 3 High (`H1`–`H3`), 7 Medium (`M1`–`M7`), 2 Low (`L1`–`L2`). All 12 findings remediated in `e364be2` (with 4 targeted regression suites) + `368f2d9` (`army_center_breakthrough` showcase flank balance so live `BreakthroughExploit` + `H1` lane-closure revocation fire cleanly) + updated `showcase-and-bench.md` (`L2`).
- Final-HEAD (`368f2d9`, Pomar `0.1.3`) verification on `gpc21` (archived verbatim in `army-commander-2/gpc21-check-and-smoke-2026-12-25.log`, http://10.11.1.21:8766/_/s/qyk6s4n7si):
  - `mise run check` (`66.97 s`): `425 passed, 0 failed` (`251 core`, `167 client`, `2 reload`, `2 trials`, `3 bench-render`), `0 warnings`, `dp check` ok, `reuse lint` clean.
  - `mise run check:traps`: `251 passed, 0 failed`.
  - `.github/scripts/record-sim-digests.sh`: `exit 0` (`crush` `0xaea37ea91e5edb38`, `bench` `0x1fb7a7a685e957a4`, exact parity with `deb15`).
  - `mise run smoke`: `exit 0` (`216.14 s`, Save v22 SIGTERM/resume/reseat verified).
  - Refreshed 18× `1920×1080` showcase captures (`army_dynamic_reserves`, `army_refused_flank`, `army_center_breakthrough`).
- Final-HEAD (`368f2d9`, Pomar `0.1.3`) quiet-host `deb15` verification & showcase report (`army-commander-2/showcase-and-bench.md`, http://10.11.1.21:8766/_/s/2bpgraiyzk; raw log `army-commander-2/deb15-bench-2026-12-25.log`, http://10.11.1.21:8766/_/s/6l3vvcmwm3):
  - `net-hash` 1t == 4t exact agreement on `eight`, `eight_adaptive` (`variety=0.0`), and `eight_adaptive` (`variety=0.35`).
  - Save v22 `save-resume` 300/300 tick & final-byte parity across `coop` (1t & 4t), `four_tiers` (4t), and `coop_adaptive` (1t & 4t at `variety=0.0` & `0.35`).
  - `bench-battle` 1t == 4t bit-identical across all 13 paired scenarios, all well within the `8.0 ms` p99 gate: `--stress-128` 4t p99 `2.425 ms` (`opening 1.163 ms`, `tactical p99 0.894 ms`, `forced-review n=2 p99 0.770 ms`), `--stress-128-no-reserves` 4t p99 `2.357 ms` (`opening 1.262 ms`, `tactical p99 1.025 ms`, `forced-review n=2 p99 0.799 ms`), `--stress-128-forced-review` 4t p99 `1.690 ms` (`forced-review n=3 p50 0.597 ms / p99 0.789 ms`).
  - `bench-net` zero wire changes (`lockstep` 0 stalls / 0 desyncs / `0.038 Mbit/s`; `snapshot eight` `0.443 Mbit/s` with pre-existing `1 late` `worst 251.0 ms` `OVER` and `snapshot five` `0.330 Mbit/s` with pre-existing `15/16 shown` `OVER`, both disclosed verbatim) and `bench-trials` calibration stable (`100:175`, `100:147`, `100:140`, pace `68 s` / `102 s`).

## Harvest
- [x] decision: `D-ERTKHWE7GACYMUZU` Army commander freezes dynamic reserves at tick 0 and gates rearward echeloning on one-shot lateral shifts.
- [x] backlog: `B-EUOV2PBIFA2GYKA3` Calibrate `opening_variety_margin` for adaptive personas via multi-seed 5-plan sweeps.
