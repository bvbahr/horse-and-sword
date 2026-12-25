# Design — `task/formation-drill-rename` (`U-NGOOQGWH5IGPPCNQ`)

Promoted from `B-ANLBFXKR73JX2DYI` ("Rename company terminology to formation behaviour").

## 1. Problem & Terminology Split

The owner established **Formation** (not "company") as the game's canonical tactical unit term (`2026-12-23`), and all newer Layer 3 / Layer 4 code already uses `Formation`. However, Layer 2 still mixes "company" across 32 code, content, save, client, bench, and test files (plus 2 `core/net/testdata/` symlinks).

Crucially, `content/battle/formations.json` **already exists** for formation **geometry/shape** (`content::Shape`: `line`, `block`, `column`, `press`, `wing` — columns, file spacing, rank spacing), and `world::Formation` already names the live runtime entity in `core/battle/world.pmr`. Meanwhile `content/battle/companies.json` and `core/battle/company.pmr` govern **formation drill / manoeuvre behaviour** (leashes, wheeling, cohesion, contact hysteresis, lateral shift, casualty compaction, contact wrap).

Renaming `company` -> `formation` blindly would collide with both `formations.json` (`Shape`) and `world::Formation`. Instead, we adopt **Formation Drill** (`drill` / `drills`) for Layer 2 behaviour profiles and engine module, while renaming `World.company_snaps` (whose element type is already `world::FormationSnap`) to `World.formation_snaps` and `sim::company_target_of` to `sim::formation_target_of`.

This follows the repo's single-word module/content convention (`brains.json`/`brain.pmr`/`BrainProfile`, `items.json`/`items.pmr`, `melee.json`/`melee.pmr`, `formations.json`/`Shape`) and directly satisfies `B-ANLBFXKR73JX2DYI` ("distinguishing formation shape/layout from formation behaviour/drill").

## 2. Complete Rename Mapping

| Surface | Before | After |
|---|---|---|
| Content file | `content/battle/companies.json` | `content/battle/drills.json` |
| Testdata symlinks | `core/net/testdata/battle/companies.json`, `core/net/testdata/sideways/companies.json` | `core/net/testdata/battle/drills.json`, `core/net/testdata/sideways/drills.json` (`-> ../../../../content/battle/drills.json`) |
| Top-level JSON key (`drills.json`) | `"companies"` | `"drills"` |
| Profile IDs inside `drills.json` | `professional_line`, `levy_mob`, `cavalry_wing`, `brawl`, `rabble_line` | **Unchanged** (no `"company"` substrings; preserves Save ID stability) |
| Troop & scenario override JSON key | `"company"` (`units.json`, `scenarios/crush.json`, `scenarios/crush_1k.json`, inline test JSON in `content_test.pmr` & `room_test.pmr`) | `"drill"` |
| Layer 2 module & unit test | `core/battle/company.pmr`, `core/battle/company_test.pmr` | `core/battle/drill.pmr`, `core/battle/drill_test.pmr` |
| Content loader symbols (`core/battle/content.pmr`) | `COMPANIES = "companies"`, `CompanyProfile`, `parse_companies`, `read_companies`, `companies_from_reader`, `Troop.company`, `Group.company`, `Content.companies` | `DRILLS = "drills"`, `DrillProfile`, `parse_drills`, `read_drills`, `drills_from_reader`, `Troop.drill`, `Group.drill`, `Content.drills` |
| Content validation errors (`core/battle/content.pmr`) | `"name a company of companies.json"` | `"name a drill of drills.json"` |
| World state (`core/battle/world.pmr`) | `Formation.company`, `World.companies`, `World.company_snaps` | `Formation.drill`, `World.drills`, `World.formation_snaps` |
| Retune error (`core/battle/world.pmr`) | `"units[${index}].company, which formations bind at spawn"` | `"units[${index}].drill, which formations bind at spawn"` |
| Layer 1/2 integration (`core/battle/sim.pmr`, `sim_test.pmr`, `orders.pmr`, `orders_test.pmr`, `geometry.pmr`, `ai.pmr`, `ai_assess.pmr`, `ai_test.pmr`, `ai_plan_test.pmr`, `runner_test.pmr`) | `import "./company"`, `company::step`, `company_target_of`, `w.companies`, `form.company`, `w.company_snaps` | `import "./drill"`, `drill::step`, `formation_target_of`, `w.drills`, `form.drill`, `w.formation_snaps` |
| Abbreviated test/bench company locals (`content_test.pmr`, `ai_test.pmr`, `orders_test.pmr`, `sim_test.pmr`, `host_test.pmr`, `bench/battle/main.pmr`) | `"test_co"`, `line_co`, `cav_co`, `brawl_co`, `mov_comp_idx`, `edited_comps`, `comp` (drill selection) | `"test_drill"`, `line_drill`, `cav_drill`, `brawl_drill`, `mov_drill_idx`, `edited_drills`, `drill` *(keep compaction `comp` at `sim_test.pmr` untouched)* |
| Save layer (`core/save/battle.pmr`, `battle_test.pmr`, `host_test.pmr`) | `w.companies[formation.company]`, `"a formation's company id"`, `company_id`, comments & test names | `w.drills[formation.drill]`, `"a formation's drill id"`, `drill_id`, comments & test names |
| Hot-reload tests (`dev/battle/reload_test.pmr`, `core/battle/world_test.pmr`) | `"companies.json"`, `applies_live("companies")`, test names & variables | `"drills.json"`, `applies_live("drills")`, test names & variables |
| Client (`client/command.pmr`, `served.pmr`, `served_test.pmr`, `idle.pmr`) | `FormationMeta.profile: battle_content::CompanyProfile`, `battle.companies[group.company]`, idle comment | `FormationMeta.drill: battle_content::DrillProfile`, `battle.drills[group.drill]`, updated comment |
| Benchmarks & trials (`bench/battle/main.pmr`, `bench/battle/workload.pmr`, `bench/trials/plan.pmr`) | `battle.companies`, `group.company`, `"  company: mean_scatter..."` | `battle.drills`, `group.drill`, `"  formation: mean_scatter..."` |
| `.work/decisions/` `refs:` (checked by `dp check`) | `D-R2I3PI5SLS7CJUJK` (`core/battle/company.pmr#step`, `content/battle/companies.json`), `D-RBO3HAGVEEIUFIWW` (`core/battle/company.pmr#step`) | `core/battle/drill.pmr#step`, `content/battle/drills.json` (plus prose pointer in `D-R2I3PI5SLS7CJUJK`) |

### Semantic Split for Comments & Assertions
Never apply blind `s/company/drill/` substitution to prose or test assertions:
- **Runtime tactical body** -> `formation` (e.g. `Formation -> Soldier directive`, `formation anchor`, `formations are engaged before save`, `distributed across a formation`, `leashed formation soldier`, `disciplined formations`, `formation contact share`).
- **Layer 2 behaviour profile / engine module** -> `drill` (e.g. `drill profile`, `drills.json`, `drill::step`, `formation's drill id`).

## 3. Compatibility, Determinism & Safety Invariants

1. **Zero behavioral or physics changes**:
   - No numeric values, algorithm order, hash inputs in `world::digest`, or order wire formats change.
   - `world::digest` hashes `#cast(u32, formation.shape), #cast(u32, formation.drill)` in the exact same order, so `bench/sim-checkpoints.json` (`crush` `0xaea37ea91e5edb38`, `bench` `0x1fb7a7a685e957a4`) must remain **bit-identical**.
   - `net-hash` (1t == 4t), `save-resume` (1t & 4t), and `bench-trials` must remain **bit-identical** on quiet `deb15.lan`.
2. **Save v22 binary layout unchanged (`core/save/header.pmr` stays `VERSION = 22`)**:
   - `core/save/battle.pmr` writes `w.drills[formation.drill].id` (the exact same profile ID strings: `"professional_line"`, `"levy_mob"`, `"cavalry_wing"`, `"brawl"`, `"rabble_line"`).
   - Zero bytes of the Save v22 payload format change (`header.pmr`: "The version is bumped by any change to what is written, by any save").
   - `Content.digest` changes automatically because `Reader.load_hashed` hashes document names (`"drills"` vs `"companies"`) and updated JSON text (`drills.json`, `units.json`, `crush.json`, `crush_1k.json`), so pre-rename Save v22 files fail closed under `SameContent` (`OtherContent`) and migrate cleanly under `EditedContent`.
3. **Hot-reload restart-only policy preserved**:
   - `world::applies_live` uses an explicit allowlist (`"tuning", "units", "items", "quality" => true`, `else => false`), so `"drills"` stays restart-only without modifying `applies_live`.
   - `world::retune` continues to refuse troop drill rebinds (`units[i].drill`) while allowing order/unused-entry changes in `drills.json` with preserved `w.drills` indices.
4. **Explicitly out of scope (non-Layer-2 uses)**:
   - `client/ui/demo.pmr` (7 lines): in-world mercenary free-company roster UI mockup (`"COMPANY OF THE ASHEN STAG"`, `"COMPANY READY FOR MUSTER"`). Not Layer 2 tactical formations.
   - `content/render/scenarios/idle_company.json`, `content/render/cameras/idle_company.json`, and `client/scenario_test.pmr` (`"idle_company"`): render-only idle pose study fixture name; keeping it untouched avoids breaking external render scripts or shelf links unless the reviewer/owner asks to rename it too.
   - Historical `.work/learnings/` prose (`L-2ZBYVQN5GHBDWV63`, `L-5CV3Z6RFD5GP4DI7`) and sibling active units (`.work/slice/`, `.work/task/`, `.work/backlog/`) which belong to other worktrees/history and have no broken `refs:`.
5. **Merge hygiene with active sibling branches**:
   - Known overlapping branches (`origin/s-arms-length` on `content/battle/companies.json` + `core/battle/{content,sim}*`, `origin/soldier-record` on `core/battle/*` + `core/save/*`): keep commits clean and atomic using `git mv` so git rename detection (`-M`) tracks `company.pmr -> drill.pmr` and `companies.json -> drills.json` cleanly during sibling rebases.
