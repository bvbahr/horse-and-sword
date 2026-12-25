# Implementation Plan — `task/formation-drill-rename` (`U-NGOOQGWH5IGPPCNQ`)

## Step 0 — Design & Plan Review (Complete)
- [x] Initialize `task/formation-drill-rename` (`U-NGOOQGWH5IGPPCNQ`) in isolated worktree `/scratch/agent2/horse-and-sword/formation-drill-rename` from `main` (`de91f50`), consuming `B-ANLBFXKR73JX2DYI`.
- [x] Run read-only `agent-herder` `agy` `carbon-high` review of `DESIGN.md`, `PLAN.md`, and affected files (`APPROVE WITH NOTES`: 0 Critical, 0 High, 3 Medium, 4 Low/Nits); archived on `dert` shelf (`formation-drill-rename/design-review-carbon.md`, http://10.11.1.21:8766/_/s/dsjnzcpbc2).
- [x] Integrate all Medium & Low review findings into `DESIGN.md` / `PLAN.md` / `STATE.md`, move task to `execute`, and commit Step 0 separately before Step 1.

## Step 1 — Atomic Content, Module, and Code Rename (Always-Green)
Because `companies.json` -> `drills.json`, `"company"` -> `"drill"`, `company.pmr` -> `drill.pmr`, and `CompanyProfile` -> `DrillProfile` are compile-time coupled across `core/`, `content/`, `client/`, `bench/`, `dev/`, and `core/net/testdata/`, apply the mechanical rename in one coherent, always-green commit using `git mv` so git rename detection stays 100% intact:
- [ ] `git mv content/battle/companies.json content/battle/drills.json` (update top-level `"companies"` -> `"drills"`).
- [ ] Replace symlinks `core/net/testdata/{battle,sideways}/companies.json` with `drills.json -> ../../../../content/battle/drills.json`.
- [ ] Update `"company"` -> `"drill"` in `content/battle/units.json`, `content/battle/scenarios/crush.json`, and `content/battle/scenarios/crush_1k.json`.
- [ ] `git mv core/battle/company.pmr core/battle/drill.pmr` and `git mv core/battle/company_test.pmr core/battle/drill_test.pmr`, applying the semantic split (live body -> `formation`, Layer 2 profile/module -> `drill`).
- [ ] Update `core/battle/{content,content_test,world,world_test,orders,orders_test,geometry,sim,sim_test,ai,ai_assess,ai_test,ai_plan_test,runner_test}.pmr` and `core/net/room_test.pmr` — including abbreviated `_co` / `mov_comp_idx` / `"test_co"` identifiers (leaving compaction `comp` at `sim_test.pmr:838` untouched) and 3 explicit fail-closed loader tests in `content_test.pmr` (bad `units[0].drill`, bad `sides[0].groups[0].drill`, and legacy `"company"` key refusal).
- [ ] Update `core/save/{battle,battle_test,host_test}.pmr` (including `edited_comps` -> `edited_drills`) and `dev/battle/reload_test.pmr`.
- [ ] Update `client/{command,served,served_test,idle}.pmr` (`FormationMeta.drill: battle_content::DrillProfile`), `bench/battle/{main,workload}.pmr` (`line_drill`, `cav_drill`, `"  formation: mean_scatter..."`), and `bench/trials/plan.pmr`.
- [ ] Update `refs:` (and prose path pointer) in `.work/decisions/D-R2I3PI5SLS7CJUJK-*.md` and `D-RBO3HAGVEEIUFIWW-*.md`.
- [ ] Audit with `rg -i "compan" --glob '!.work/**' --glob '!.git/**'` AND `rg -n "(_co\b|\bedited_comps\b|\bmov_comp_idx\b|\"test_co\")" core bench client dev` to confirm zero unintended Layer 2 leftovers.
- [ ] Run `mise run check` (`0 warnings`, `dp check`, `reuse lint`) and commit (`Work: U-NGOOQGWH5IGPPCNQ`).

## Step 2 — Full Verification & Quiet-Host `deb15.lan` Parity
- [ ] Run `mise run check`, `mise run check:traps`, `mise run build:bench-battle` BEFORE `.github/scripts/record-sim-digests.sh "$HAS_OUT/bench-battle" bench/sim-checkpoints.json`, and `mise run smoke` on `gpc21`.
- [ ] Build release binaries locally under `$HAS_BUILD`, copy to quiet `ssh deb15.lan`, and verify:
  - `net-hash` (1t == 4t bit-identical across `eight` & `eight_adaptive`),
  - `save-resume` (Save v22 1t & 4t bit-identical across `coop`, `four_tiers`, `coop_adaptive`),
  - `bench-battle` (bit-identical checkpoints matching `crush` `0xaea37ea91e5edb38` & `bench` `0x1fb7a7a685e957a4`, within `8.0 ms` p99 gate),
  - `bench-trials` (exact parity with pre-rename baseline).
- [ ] Archive review + verification summary on `dert` shelf (`/opt/coding/share/horse-and-sword/formation-drill-rename/`), commit & push shelf.
- [ ] Update `STATE.md`, push `origin/formation-drill-rename`, and open PR against `main`.
