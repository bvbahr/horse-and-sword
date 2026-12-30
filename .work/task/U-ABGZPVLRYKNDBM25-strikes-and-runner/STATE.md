---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - 'content/battle/melee.json and core/battle/melee.pmr add optional contact_hits: bool (default false, shipped false, hashed into melee digest) so existing battle digests and net:hash remain bit-identical'
  - 'core/battle/world.pmr, core/battle/sim.pmr, and core/net/fight.pmr add forms handle, landed: Array[u8], spent: Array[bool], can_hold_spent, conditional world::digest, non-persisted per-tick scratch stands/touch/prev_heading/max_went_m, Blow.strike_tick: u8, and lifecycle cleanup across blow end, recovery, and new blows'
  - core/battle/strikes.pmr implements parallel-safe stand (2-DOF mounted Stand.of, unrigged rig == -1 safe, effective_guard, exact dynamic max_went_m), sound Area.of (per-tick span_far_m + max(forms.widest_m, forms.farthest_m) + went_a + max_went_m + rounding slack, zero hardcoded WENT_MOST_M), and first_touch under D-ENMXGY6ZVKDLQPSP (comrades included, clash = true unconditionally, deterministic total-order tie-break)
  - core/battle/runner.pmr (race-free generation-checked multi-phase dispatch + atomic max_went_m reduction), core/net/session.pmr, and bench/battle/main.pmr wire Phase.Stand and Phase.Strike, skipped in O(1) when not w.melee.contact_hits
  - core/battle/strikes_test.pmr, core/net/session_test.pmr, core/battle/melee_test.pmr, and core/battle/world_test.pmr prove 0 mismatches vs O(N^2) brute force (including >=15 m/s cavalry, dense crush, controlled dynamic Rig.pin solid winning contact, comrades, at-rest shields, idle weapons, starts-inside, unrigged ranged), 1t==4t bit-identical touch/max_went_m/digest, bit-identical net:hash (0x34a5b8fbf1cdd8de), and all repo gates (mise run check, cross-OS pomar check --time, fmt, check-line-starts, reuse lint, dp check, save:resume 4/4) pass
---

# task/strikes-and-runner

## Purpose
Deliver `5m` Task 3a under `slice/s-contact-hits` (`U-52SSQNBTD6VKASUS`): add the `contact_hits: false` feature flag, `World` contact state and blow/recovery lifecycle, `core/battle/strikes.pmr` (parallel `stand` with dynamic `max_went_m` and `strike` under `D-ENMXGY6ZVKDLQPSP`), and race-free generation-checked `Phase.Stand` / `Phase.Strike` dispatch in `runner.pmr`, `core/net/session.pmr`, and `bench/battle/main.pmr` (split cleanly from Save v31 persistence in sibling `U-LNAQXX26NWDSTRH3` `task/contact-save-v31`).

## Scope
In: `content/battle/melee.json`, `core/battle/{melee,world,sim,strikes,runner}.pmr`, `core/net/{fight,session}.pmr`, `bench/battle/main.pmr`, plus `core/battle/{melee,world,strikes}_test.pmr`, `core/net/session_test.pmr`, and `core/save/host_test.pmr` arena sizing if needed for expanded `World` scratch.
Out: `core/bytes.pmr`, `core/save/{header,battle,battle_test}.pmr`, Save v31 persistence & `EditedContent` reconciliation (`U-LNAQXX26NWDSTRH3` `task/contact-save-v31`), `sim.pmr` combat resolution (`touch_lands`, `foresee_stops` — Task 4), `core/net/{rewind,snapshot,room}.pmr` (Task 5), `client/` (Slot 1 & Task 6), `content/render/`, Protocol version bumps, enabling `contact_hits: true` (Task 7).

## Context & constraints
- Split from `task/strikes-and-world-state` under `Reviews end` after `astra` VP1 (`0H/1M/0L`) confirmed all runtime `strikes`, `runner`, `World`, and lifecycle code clean while isolating 1 Medium exclusively in `core/save/battle.pmr` `EditedContent` timing-shrink reconciliation (`U-LNAQXX26NWDSTRH3`).
- Read-only reference branch `strikes-and-world-state` (`c59807c5`) holds the verified runtime code; delete that reference branch once both `U-ABGZPVLRYKNDBM25` and `U-LNAQXX26NWDSTRH3` land.
- Follows `D-ENMXGY6ZVKDLQPSP`, `D-RPXTEBYEFLLWUSEA`, `L-SAG26UYNULBIZRSI`, `L-S6J4ZZFS5XLTAQFI`, `L-UJFFQI3NRMDSAH6M`, `L-BFHCXQZ3IBDTTAUN`, `L-5AXQQ7XJNBCBYZL5`, `L-PH7W7YTRVO6ZH7UF`.

## Next
Create worktree `/scratch/agent1/horse-and-sword/strikes-and-runner` off `origin/main`, extract clean runtime-only Task 3a from read-only reference `c59807c5`, verify all gates (`mise run check`, `net:hash`, `save:resume` 4/4, cross-OS `--time`), pass fresh `astra` review, and land via `mise run land`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
