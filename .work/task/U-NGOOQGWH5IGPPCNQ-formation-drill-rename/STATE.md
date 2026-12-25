---
phase: execute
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
Execute Step 1 atomic `git mv` + code/content/decision-ref rename across all 32 files + 2 testdata symlinks + 2 decision records, add fail-closed `"drill"` / legacy `"company"` loader tests, verify on `gpc21` and quiet `deb15.lan`, and open PR against `main`.

## Evidence
- Initialized `task/formation-drill-rename` (`U-NGOOQGWH5IGPPCNQ`) from `B-ANLBFXKR73JX2DYI` in `/scratch/agent2/horse-and-sword/formation-drill-rename` (`de91f50`).
- Read-only `agent-herder` `agy` `gemini-4-carbon-high` design & plan review completed (`APPROVE WITH NOTES`: 0 Critical, 0 High, 3 Medium, 4 Low/Nits; archived on `dert` shelf at `formation-drill-rename/design-review-carbon.md`, http://10.11.1.21:8766/_/s/dsjnzcpbc2). All 7 findings incorporated into `DESIGN.md`, `PLAN.md`, and `STATE.md`.

## Harvest
- [ ] decision: document canonical battle terminology split (`Formation` runtime entity, `formations.json` / `Shape` geometry, `drills.json` / `DrillProfile` Layer 2 behaviour, campaign mercenary `company` distinct) so `dp find` surfaces it.
