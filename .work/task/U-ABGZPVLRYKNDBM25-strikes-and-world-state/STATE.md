---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - 'content/battle/melee.json and core/battle/melee.pmr add optional contact_hits: bool (default false, shipped false, hashed into melee digest) so existing battle digests and net:hash remain bit-identical'
  - 'core/battle/world.pmr adds forms handle, persisted landed: Array[u8] and spent: Array[bool], non-persisted per-tick scratch stands/touch/max_went_m, and Blow.strike_tick: u8; core/save/header.pmr bumps Save VERSION 30 -> 31 and core/save/battle.pmr persists and validates landed and spent (2 B/agent) across SameContent, EditedContent, and corrupt-save refusal'
  - core/battle/strikes.pmr implements parallel-safe stand (2-DOF mounted Stand.of, unrigged rig == -1 safe, effective_guard, exact dynamic max_went_m), sound Area.of (per-tick span_far_m + max(forms.widest_m, forms.farthest_m) + went_a + max_went_m + rounding slack, zero hardcoded WENT_MOST_M), and first_touch under D-ENMXGY6ZVKDLQPSP (comrades included, clash = true unconditionally, deterministic total-order tie-break)
  - core/battle/runner.pmr (race-free generation-checked multi-phase dispatch + atomic max_went_m reduction), core/net/session.pmr, and bench/battle/main.pmr wire Phase.Stand and Phase.Strike, skipped in O(1) when not w.melee.contact_hits
  - core/battle/strikes_test.pmr and core/save/battle_test.pmr prove 0 mismatches vs O(N^2) brute force (including >=15 m/s cavalry, dense crush, 2-DOF mounted Rig.pin, comrades, at-rest shields, idle weapons, starts-inside, unrigged ranged), 1t==4t bit-identical touch/max_went_m/digest, Save v31 roundtrip + corrupt/edited-content checks, bit-identical net:hash (0x34a5b8fbf1cdd8de), and all repo gates (mise run check, cross-OS pomar check --time, fmt, check-line-starts, reuse lint, dp check, save:resume 4/4) pass
---

# task/strikes-and-world-state

## Purpose
Deliver `5m` Task 3 under `slice/s-contact-hits` (`U-52SSQNBTD6VKASUS`): add the `contact_hits: false` feature flag, `core/battle/strikes.pmr` (parallel `stand` with dynamic `max_went_m` and `strike` under `D-ENMXGY6ZVKDLQPSP`), `World` contact state + Save `VERSION` `30 -> 31` (`landed`, `spent`), and race-free generation-checked `Phase.Stand` / `Phase.Strike` dispatch in `runner.pmr`, `core/net/session.pmr`, and `bench/battle/main.pmr`.

## Scope
In: `content/battle/melee.json`, `core/battle/{melee,world,strikes,runner}.pmr`, `core/net/session.pmr`, `core/save/{header,battle}.pmr`, `bench/battle/main.pmr`, plus new `core/battle/strikes_test.pmr` and updated `core/battle/{melee,world}_test.pmr`, `core/save/{battle,host}_test.pmr`.
Out: `core/battle/sim.pmr` combat resolution (`touch_lands`, `foresee_stops` — Task 4), `core/net/{rewind,fight,snapshot,room}.pmr` (Task 5), `client/` (Slot 1 & Task 6), `content/render/`, Protocol version bumps (stays Protocol v26), enabling `contact_hits: true` (Task 7).

## Context & constraints
- Prerequisites Task 1 (`U-D6JK4RE7QGT5V6NY`, 2-DOF contact & bounds), Task 2 (`U-YWKMMSPIF7OPNNX2`, cramped vertical choice), and `U-4VCJQUFGU45YZNRO` (`task/rig-pin-2dof-contact`) are all live on `main`.
- Save `VERSION` on `main` is `30`, so this task bumps `30 -> 31` (`L-C2GBSAM7VDN2D43G`).
- Architecture & disproving bounds: `gpc21:/scratch/agent1/horse-and-sword/scratch/s-contact-hits-plan/REPORT.md`.
- Follows `D-ENMXGY6ZVKDLQPSP`, `D-RPXTEBYEFLLWUSEA`, `L-SAG26UYNULBIZRSI`, `L-S6J4ZZFS5XLTAQFI`, `L-UJFFQI3NRMDSAH6M`, `L-WOHG5J7H6X2YY4HE`, `L-BFHCXQZ3IBDTTAUN`, `L-5AXQQ7XJNBCBYZL5`, `L-PH7W7YTRVO6ZH7UF`.

## Next
Coder (`neon-xhigh`) implementing `U-ABGZPVLRYKNDBM25` on branch `strikes-and-world-state` in Slot 2; on completion, run independent `astra` code review before landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
