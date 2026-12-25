---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-25
success_criteria:
  - Rename `core/battle/company.pmr`, `content/battle/companies.json`, and `CompanyProfile`/`Formation.company` identifiers cleanly to formation behaviour/drill terminology (distinguishing formation shape/layout from formation behaviour/drill)
  - Keep saves, content validation, and all tests passing
  - Preserve bit-identical simulation digests (`bench/sim-checkpoints.json`), `1t == 4t` determinism, Save v22 wire layout, and hot-reload restart-only guards, verified by `mise run check`, `check:traps`, `smoke`, and quiet-host `deb15.lan` parity
---

# task/formation-drill-rename

## Purpose
Rename Layer 2 company terminology (`company.pmr`, `companies.json`, `CompanyProfile`, `Formation.company`, `company_snaps`, and related JSON/code/test/doc identifiers) cleanly to formation drill terminology (`drill.pmr`, `drills.json`, `DrillProfile`, `Formation.drill`, `formation_snaps`) while preserving bit-identical simulation, Save v22 wire layout, and zero behavior changes.

## Scope
In:
- `content/battle/companies.json` -> `content/battle/drills.json` (`"companies"` -> `"drills"`), keeping profile IDs unchanged (`professional_line`, `levy_mob`, `cavalry_wing`, `brawl`, `rabble_line`).
- `core/net/testdata/{battle,sideways}/companies.json` -> `drills.json` symlinks.
- `content/battle/units.json`, `content/battle/scenarios/{crush,crush_1k}.json` (`"company"` -> `"drill"`).
- `core/battle/company.pmr` -> `core/battle/drill.pmr`, `core/battle/company_test.pmr` -> `core/battle/drill_test.pmr`.
- All Layer 2 / sim / orders / AI / world / content / save / client / bench / reload references (`CompanyProfile` -> `DrillProfile`, `Troop.company`/`Group.company`/`Formation.company` -> `.drill`, `Content.companies`/`World.companies` -> `.drills`, `World.company_snaps` -> `World.formation_snaps`, `sim::company_target_of` -> `sim::formation_target_of`, `parse_companies` -> `parse_drills`, etc.).
- `.work/decisions/` `refs:` in `D-R2I3PI5SLS7CJUJK` and `D-RBO3HAGVEEIUFIWW` so `dp check` resolves every ref.

Out:
- Any simulation, physics, AI, balance, or Save v22 binary layout changes.
- In-world mercenary company mockup text in `client/ui/demo.pmr` (`"COMPANY OF THE ASHEN STAG"`).
- Render fixture name `idle_company` (`content/render/{scenarios,cameras}/idle_company.json`, `client/scenario_test.pmr`) unless review/owner requests renaming it.
- Historical prose in `.work/learnings/` and unrelated active sibling `.work/` units.

## Context & constraints
- Owner preference (`2026-12-23`, `B-ANLBFXKR73JX2DYI`): Formation is the canonical tactical unit term; distinguish formation geometry/shape (`formations.json` / `Shape`) from formation drill/behaviour (`drills.json` / `DrillProfile`).
- `D-R2I3PI5SLS7CJUJK` & `D-RBO3HAGVEEIUFIWW`: structural/local decisions citing `core/battle/company.pmr#step` and `content/battle/companies.json`.
- `core/save/header.pmr`: `VERSION` bumps only when serialized save bytes change; `battle.pmr` writes drill profile ID strings verbatim, while `Content.digest` updates automatically from `"drills"` and updated JSON files.
- Overlap with active branches (`origin/s-arms-length`, `origin/soldier-record`): use `git mv` cleanly and keep commits minimal and atomic to simplify sibling rebases.

### Origin
Promoted from backlog: B-ANLBFXKR73JX2DYI Rename company terminology to formation behaviour

### Why
The owner prefers Formation over company as the game's canonical term (2026-12-23). Layer 2 currently uses `company.pmr`, `companies.json`, and `Formation.company` across ~32 files (`core/`, `content/`, `bench/`, `client/`, `core/save/`, `dev/`). Doing this sooner rather than later avoids accumulating further `company` references across upcoming work.

### Done-when
- Rename `core/battle/company.pmr`, `content/battle/companies.json`, and `CompanyProfile`/`Formation.company` identifiers cleanly to formation behaviour/drill terminology (distinguishing formation shape/layout from formation behaviour/drill)
- Keep saves, content validation, and all tests passing
- Bit-identical simulation digests and quiet-host `deb15.lan` parity verified, reviewed by `agy` `carbon-high`, and PR opened

### Notes
- Worktree: `/scratch/agent2/horse-and-sword/formation-drill-rename` (branch `formation-drill-rename` from `main` `de91f50`).

## Next
PR #14 merged to `main` (`e1c197f`), canonical terminology decision harvested (`D-4MP2GYKO67IGDJCY`); closing `U-NGOOQGWH5IGPPCNQ`.

## Evidence
- Initialized `task/formation-drill-rename` (`U-NGOOQGWH5IGPPCNQ`) from `B-ANLBFXKR73JX2DYI` in `/scratch/agent2/horse-and-sword/formation-drill-rename` (`de91f50`).
- Read-only `agent-herder` `agy` `gemini-4-carbon-high` design & plan review completed (`APPROVE WITH NOTES`: 0 Critical, 0 High, 3 Medium, 4 Low/Nits; archived on `dert` shelf at `formation-drill-rename/design-review-carbon.md`, http://10.11.1.21:8766/_/s/dsjnzcpbc2). All 7 findings incorporated into `DESIGN.md`, `PLAN.md`, and `STATE.md` (`3f660a0`).
- Step 1 atomic rename committed (`35cd56d`, 38 files changed; `git mv` similarity: `drills.json` 99%, `drill.pmr` 96%, `drill_test.pmr` 94%), including fail-closed `"drill"` / legacy `"company"` loader tests in `core/battle/content_test.pmr`; `mise run check` passed (426/426 tests, 0 warnings, `dp check` ok, `reuse lint` 860/860).
- Step 2 verification passed on `gpc21` (http://10.11.1.21:8766/_/s/2ip4ws3uqm): `check:traps` 252/252, `record-sim-digests.sh` exact baseline parity (`crush` @ 600 `0xaea37ea91e5edb38`, `bench` @ 3600 `0x1fb7a7a685e957a4`), and `smoke` exit 0.
- Step 2 quiet-host `deb15.lan` parity suite passed (http://10.11.1.21:8766/_/s/poxbgjuesf, summary http://10.11.1.21:8766/_/s/tw3mcjy67e): `net-hash` 1t == 4t (`eight`, `eight_adaptive`), `save-resume` Save v22 300/300 tick + final-byte parity (`coop` 1t/4t, `four_tiers` 4t, `coop_adaptive` 4t), `bench-battle` 1t == 4t within `8.0 ms` p99 gate (`crush` 4t p99 `1.488 ms`, `bench` 4t p99 `1.131 ms`, `coop` 4t p99 `1.093 ms`, `stress_128` 4t p99 `2.278 ms`), and `bench-trials` exact baseline parity (`100:175`, `100:147`, `100:140`, pace `68 s` / `102 s`).
- PR #14 merged to `main` (`e1c197f088d502831c8af38aea9c3003964b046d`, 2026-12-25).

## Harvest
- [x] decision: document canonical battle terminology split (`Formation` runtime entity, `formations.json` / `Shape` geometry, `drills.json` / `DrillProfile` Layer 2 behaviour, campaign mercenary `company` distinct) so `dp find` surfaces it — recorded as `D-4MP2GYKO67IGDJCY`.
