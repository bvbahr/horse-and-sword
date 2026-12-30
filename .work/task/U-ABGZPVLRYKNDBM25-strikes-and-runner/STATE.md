---
phase: finalize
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
Ready to close: landed on `origin/main` as `46cf04f8` after independent `astra` Round 1 `APPROVE` (`0H/0M/1L`) and full stamped gates.

## Evidence
- **Landed commit:** `46cf04f8` on `origin/main` (commits `9bff0b99`, `7f5f817a`; strict 14-file runtime-only scope, Save `VERSION = 30` unchanged).
- **Independent review (`astra`, `openai-codex/gpt-6.3-astra`, `%304`):** **`VERDICT: APPROVE` (`0 High, 0 Medium, 1 Low`)** — 1 Low (`core/battle/world_test.pmr:451-464` seed nonzero `landed`/`spent` before `begin_swap`) deferred into sibling `U-LNAQXX26NWDSTRH3`.
- **Tests & proofs (`U-ABGZPVLRYKNDBM25-split/{proofs,gates}-r1.log`):**
  - `core/battle/strikes_test.pmr`: `3 passed, 0 failed` (0-mismatch vs $O(N^2)$ brute force across `>= 15 m/s` cavalry, dense 76-agent crush, controlled dynamic `Rig.pin` solid winning-contact proof at ±55° yaw, unrigged archers, and 50,000 m wide fields).
  - `core/net/session_test.pmr`: `2 passed, 0 failed` (1t == 4t == `session::step` bit-identity over 80 ticks of `crush_1k` with `contact_hits = true` + 4t generation stress).
  - `core/battle/melee_test.pmr`: `11/11`, `core/battle/world_test.pmr`: `7/7`, `core/save/battle_test.pmr`: `22/22`, `core/save/host_test.pmr`: `30/30`.
  - `mise run check`: **PASS** (`919` Pomar tests + 2 toolchain + 37 Python tests, 0 failed).
  - `mise run net:hash`: **PASS** (`0x34a5b8fbf1cdd8de`, `1 thread(s) and 4 agree`).
  - `mise run save:resume`: **PASS (4/4)** (300/300 identical ticks, byte-identical end saves).
  - Cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings --time`: `337 / 337 / 334` modules, 0 warnings; `fmt`, `check-line-starts`, `reuse lint --lines`, `dp check` all PASS (`ok (1 root)`).

## Harvest
- [x] learning: `max(forms.widest_m, forms.farthest_m)` broadphase bound under `clash = true` and downstream companion-test placement for cross-layer runner/session tests (`L-PGKD3KJSU2NSV746`).
- [x] backlog: Fold `astra` Low finding (`core/battle/world_test.pmr:451-464` seed nonzero `landed`/`spent` before `begin_swap`) into sibling `U-LNAQXX26NWDSTRH3` (`task/contact-save-v31`).
