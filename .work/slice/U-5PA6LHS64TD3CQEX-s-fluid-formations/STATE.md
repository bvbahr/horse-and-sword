---
phase: finalize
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
- Dynamic per-formation frontage/depth reshaping & target facing on move orders (`core/battle/world.pmr`, `orders.pmr`, `company.pmr`, `ai.pmr`, Wire v18 in `core/net/`, Save v19 in `core/save/`, and player hold-drag / `[`-`]` hotkey UX + minimal preview marks + controls card in `client/` & `content/render/`)
- Turn-in-place lateral shift kinematics for short sideways moves (`company.pmr`, `sim.pmr`)
- Cross-file casualty gap compaction & width contraction (`company.pmr`)
- Rome: Total War–style full-formation contact wrap & clean disengagement (`company.pmr`, `sim.pmr`, `geometry.pmr`, `content/battle/companies.json`)
- Full determinism (`1t == 4t`), Save v19 resume parity, `deb15.lan` performance verification, and visual evidence on dert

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
Finalized and closed after merging PR #11 (`18c205e`).

## Evidence
- Empirical oscillation reproducer run on `main` (`cb33377`): captured exact ±22.8° 5.0 s pendulum oscillation on `army_personas` `east-spear-south` (`f=9`) and ±18–23° oscillation on `coop` `west-5` / `east-5`, isolating the rotating-OBB `frontage_clearance` feedback loop and zero-margin `urgent_flank` threshold.
- Astra 6.3 (`high`) design review archived on dert: `http://10.11.1.21:8766/_/s/kku7in4u3o` (all C1–C2, H1–H10, M1–M6 incorporated).
- Astra 6.3 (`high`) implementation review (`has.fluid-impl-r1`) archived on dert: `http://10.11.1.21:8766/_/s/2cc3kj6juh`. Every finding (`H1–H4`, `M1–M8`, `L1–L3`) and all 5 verification gaps fixed with causal regression tests in `8b401f6`.
- Full test & static check (`mise run check` on `8b401f6`): `0 warnings` (`--deny-warnings`), `176` core + `101` client + `1` server + `1` bench tests passing, `dp check` and `reuse lint` clean.
- Post-fix 2,700-tick oscillation probe across `tactical_flank` (14), `army_personas` (12), `army_asymmetric` (9), `coop` (20): **0 oscillations** across all 55 formations.
- Post-fix `.github/scripts/record-sim-digests.sh` clean across all 5 checkpoint runs (`crush` 1/10/100/600, `bench` 3600).
- Post-fix `mise run smoke` on `gpc21`: exit `0` across all `render_gate*` checks, `server` + `client` join, and `dev/smoke-resume.sh`.
- Post-fix paired `deb15.lan` verification (`main cb33377` vs `branch 8b401f6`, quiet host load `0.00–0.44`):
  - `net-hash` (3600t, 1t vs 4t): bit-identical (`0x2e94ebbe7a97cf6`, `ai 0x27e56ed2ddd80e61`).
  - `save-resume` (Save v18 -> bumped to Save v19 after merging `main` `8d269f7` seat-map v18, with seat 0 `MarchMode.Lateral` 8 m shift, 1t & 4t): 300/300 ticks bit-identical and byte-identical final saves (`3305620` bytes, `0x1ee4ba57a7fc6dae`).
  - `crush` 1t/4t: `p99 3.898 / 1.322 ms` (main `3.871 / 1.391 ms`), identical `4129/5000` alive.
  - `bench` 1t/4t: `p99 1.994 / 0.914 ms` (main `1.619 / 0.783 ms`), `3580` vs `4295` alive (more engaged via contact wrap), 1t == 4t bit-identical (`0xbf391e759af54c5b`).
  - `coop` 1t/4t: `p99 1.830 / 0.962 ms` (main `1.533 / 0.789 ms`), `command (due) p99 0.130 ms`, `3454` vs `4044` alive, 1t == 4t bit-identical (`0xd041d6e75b627c79`).
  - `hosting coop` 1t: `p99 2.531 ms` (main `2.037 ms`), `384/384` avatar blows ruled, `1843` blows at avatars told.
  - `army_personas` / `tactical_flank` / `army_asymmetric` 1t (2700t): `p99 0.775 / 1.053 / 0.707 ms`, `command (due) p99 0.069 / 0.093 / 0.062 ms`.
  - `bench-trials`: `retainers-levies` `100 swordsman = 181 spearman` (`178..183`, 8/8 crossing); `without-shield` control balanced (`1.02` at 20 s, `1.06` at 60 s), unshielded ratio `1.01` at 20 s / `0.91` at 60 s (flagged for owner melee balance awareness).
- Post-fix visual & benchmark sheet archived and pushed on dert: `http://10.11.1.21:8766/_/s/xljh5yweym` (folder: `http://10.11.1.21:8766/_/s/ukgjl5d6xg`).

## Harvest
- [x] backlog: drop `B-LYGJ6CQ735NQJDZE` on finalize (`B-O67ENFMRSE4R4ODY` promoted into this slice) — dropped via `dp drop B-LYGJ6CQ735NQJDZE`
- [x] decision: heading-invariant world-space `OccupiedBox.threat_radius` (RMS around body centroid capped by packed half-diagonal) separated from OBB `frontage_clearance` for physical contact — recorded as `D-RBO3HAGVEEIUFIWW`
- [x] decision: fluid formation kinematics (reshapeable `columns`, latched `MarchMode.Lateral` turn-in-place shift, complete-rank O(M) cross-file compaction, and discipline-scaled contact wrap + clean withdrawal) — recorded as `D-R2I3PI5SLS7CJUJK`
