---
phase: finalize
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - melee.json schema supports per-aim cramped_ok (default true when omitted; shipped content/battle/melee.json marks high/low true and left/right false) and optional cramped.{side_m, front_m, back_m} in [0.0, 10.0] (shipped 0.0 so live battles stay neutral until Task 7), failing closed on invalid values and checked for parity in dev/fit_arms/check.pmr
  - With cramped.side_m == 0.0, mise run net:hash (3600 ticks, 1t vs 4t) is bit-identical to main before this change (0 world-digest diff)
  - With cramped.side_m > 0.0, an AI swordsman or clubman with a comrade or non-target enemy inside the local cramped box picks 0 horizontal blows across all 4 blow-pick sites (cock-release feint switch, cavalry charge strike, feint cock start, direct attack), switches a cocked horizontal blow to a cramped_ok aim when cramped at release, disables feinting for cramped 1-vertical weapons like club while preserving feinting for cramped 2-vertical weapons like sword, and still picks horizontal slashes in open 1v1 duels (duel target excluded)
  - Sound grid broadphase (Beside.in_range with exact corner radius sqrt((side_m+widest)^2 + (max(front_m,back_m)+widest)^2)) has 0 false negatives vs un-pruned O(N) scan including modded cramped radii > cell_size, and modded weapons with 0 cramped_ok aims fall back safely to all offered aims without panic or deadlock
  - Cross-OS compiles, dp check, reuse lint, mise run check, and mise run save:resume all pass
---

# task/cramped-vertical-choice

## Purpose
Add content-driven cramped-condition vertical attack selection (`D-ENMXGY6ZVKDLQPSP`, `D-IXVTAKKSGLMVXCRF`) across `melee.json`, `core/battle/melee.pmr`, `core/battle/sim.pmr`, and `dev/fit_arms/check.pmr`, gated neutrally at `cramped.side_m = 0.0` until `5m` Task 7 enables live contact hits.

## Scope
In:
- `content/battle/melee.json`, `core/net/testdata/battle/melee.json`, `core/net/testdata/sideways/battle/melee.json` (per-aim `cramped_ok` and optional `cramped` section with `0.0` shipped radii)
- `core/battle/melee.pmr` & `core/battle/melee_test.pmr`: `Cramped` struct, `aims[*].cramped_ok` (default `true` when omitted), `Weapon.cramped_offered`, `offered_count`, `cramped_allows`, `pick_weighted(..., cramped = false)` with fail-closed fallback when `cramped_offered == 0`
- `core/battle/sim.pmr` & `core/battle/sim_test.pmr`: sound `is_cramped` helper using `Beside.in_range` with exact corner radius `sqrt((side_m + widest)^2 + (max(front_m, back_m) + widest)^2)` called only at the 4 AI blow-pick/cock-release sites (`sim.pmr:1136, 1330, 1533, 1550`), excluding self and current `target`, plus forced switch when a cocked horizontal blow becomes cramped at release
- `dev/fit_arms/check.pmr` & `dev/fit_arms/check_test.pmr`: parity check for `cramped_ok` and `cramped.{side_m, front_m, back_m}`

Out:
- Changing `Push.from_overlaps` hot loop or steering/movement behavior
- Enabling non-zero `cramped` radii in shipped `content/battle/melee.json` (belongs to Task 7)
- Contact geometry or `contact_hits` hit resolution (Tasks 1, 3–5)

## Context & constraints
- Disproving bounds (pre-declared):
  - With `cramped.side_m == 0.0`: any (`!= 0`) world-digest diff on `mise run net:hash` vs `main` (`d438ede6`) disproves neutral parity.
  - With `cramped.side_m > 0.0`: any (`> 0`) horizontal blow (`left`/`right`) picked by an AI swordsman or clubman with a comrade or non-target enemy inside the cramped box, OR `0%` horizontal blows in open 1v1 duels (excluding duel `target`), OR any false negative vs O(N) un-pruned scan (including `cramped` radii `> cell_size`), OR any panic/freeze on a modded weapon with `0` `cramped_ok` aims disproves acceptance.
- Follows `D-ENMXGY6ZVKDLQPSP`, `D-IXVTAKKSGLMVXCRF`, `L-SAG26UYNULBIZRSI`, `L-U6462776PRGHAQIT`.


## Next
Finalize and close `U-YWKMMSPIF7OPNNX2`.

## Evidence
- Branch commits `006a0b56..857887c6`, merged `--no-ff` onto `main` at `ce18a69b`, independently reviewed by `astra` (`%238`, Verification Pass 1 `APPROVE`: `0H/0M/0L`, resolving R1 Medium non-unit facing normalization via `Point.unit_face` and R1 Low aliased radius restore in `sim_test.pmr`).
- Criterion 1 (`melee.json` schema + `dev/fit_arms/check.pmr` parity): `test_cramped_schema_defaults_and_fail_closed` and `dev/fit_arms/check.pmr` parity tests pass across `content/battle/melee.json` and both `core/net/testdata` fixtures (`cramped_ok` defaults `true`, shipped `high`/`low` `true`, `left`/`right` `false`, `cramped.{side_m, front_m, back_m}` validated in `[0.0, 10.0]` and shipped `0.0`).
- Criterion 2 (neutral parity at `cramped.side_m == 0.0`): pre-merge stamped `BASE=7d33fc0f` vs `HEAD=857887c6` (`PARITY=IDENTICAL`) and post-merge `mise run net:hash` on `ce18a69b` confirm `0` world-digest diff across 1t and 4t (`tick 900: 0x643e82787fbda339`, `tick 1800: 0xb4d8adfb2d5dcdcc`, `tick 3600: 0x34a5b8fbf1cdd8de`, `ai 0x6e834ee0324c23ea`).
- Criterion 3 (cramped vertical selection across all 4 blow-pick sites + open 1v1 duels): `test_cramped_selection_helpers_and_pick_weighted`, `test_cramped_open_duel_and_cramped_comrade_or_enemy_selection`, `test_cramped_cocked_horizontal_forces_switch_at_release`, `test_cramped_cavalry_charge_site_restricts_horizontal`, and `test_cramped_multithread_determinism_1t_vs_4t` all pass.
- Criterion 4 (sound broadphase + fail-closed modded fallback): `test_cramped_broadphase_matches_bruteforce_zero_disagreements` (including radii `> cell_size`, exact cell-multiple boundaries, non-unit/degenerate facings, and 0 `cramped_ok` fallback) proves `0` disagreements against un-pruned `O(N)` scan.
- Criterion 5 (post-merge full gates on `ce18a69b` under `pomar 0.2.0`, log `/scratch/agent1/horse-and-sword/scratch/U-YWKMMSPIF7OPNNX2-fix1/post-merge-gates.log`): cross-OS `pomar check --deny-warnings` (`linux`, `macos`, `windows`), `dp check` (`ok`), `reuse lint`, `mise run check` (`470.31s`), `mise run net:hash` (`26.34s`, 1t==4t), and `mise run save:resume` (`35.78s`, 4/4 runs byte-identical) all PASS (`POST_MERGE_GATES=PASS`).

## Harvest
- [x] learning: `L-SWIZWBQAWA6KV6VB` — `Beside.in_range` broadphase needs coordinate-scaled rounding slack on exact `cell_size` multiples and unit-normalized stored facings (`Point.unit_face`).
