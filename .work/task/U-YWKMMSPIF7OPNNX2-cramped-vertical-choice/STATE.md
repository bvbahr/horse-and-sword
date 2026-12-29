---
phase: execute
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
Dispatch coder (`neon-xhigh`) in worktree `/scratch/agent1/horse-and-sword/cramped-vertical-choice` (Slot 2) to implement and verify `U-YWKMMSPIF7OPNNX2`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
