# Design — Army Commander Brain (`slice/s-army-commander`)

Incorporates all five architectural revisions from the `gpt-6.3-astra` (`high`) review (`http://10.11.1.21:8766/_/s/6gxtbsjyby`), approved by the owner on 2026-12-23, using **Formation** as the canonical unit-of-manoeuvre term throughout all new interfaces and prose.

## 1. Layering & Authority Boundary

```text
Army Planner (core/battle/ai_plan.pmr)
    ↓ SidePlan + per-formation Assignment + PlanIntent (eligibility & policy)
Tactical Executor (core/battle/ai.pmr)
    ↓ FormationPlan tasks -> legal orders::Order (Hold / March / Engage)
Formation Brain (Layer 2: core/battle/company.pmr)
    ↓ posture, bounded wheeling, cohesion, soldier directives
Soldier Simulation (Layer 1: core/battle/sim.pmr, core/battle/melee.pmr)
```

Three concepts are strictly separated per formation:
1. **Capability** (`Capability.Line | Capability.Mobile`, plus troop `Affinity` and physical pace/footprint): immutable physical truth derived from content. Enemy formations are assessed strictly from authoritative `World` + content — never from the opposing `Commander`'s internal `Assignment` (avoiding side-processing-order bias).
2. **Assignment** (`Assignment.None | FrontLine | FlankWing | Reserve`): persisted operational intent chosen by the Army Planner.
3. **Task** (`FormationPlan.task`): active tactical execution state (`HoldLine`, `AdvanceLine`, `EngageSector`, `ReserveHold`, `ReserveReinforce`, `ScreenFlank`, `FlankStage`, `FlankStrike`) with waypoints, legs, persistence, and stall progress.

**`PlanIntent` contract:** On every tactical decision tick, `PlanIntent.resolve` builds a concrete `PlanIntent` for the side from `(SidePlan, Execution, PlanSpec, Persona)`:
- `advancing: bool` — whether front-line formations push forward.
- `sync_pace: bool` — whether leading advancing formations wait for slower neighbours (`DirectAssault` sets `false` while **always** preserving non-overlapping lateral lanes in Step D5!).
- `allow_flank_left: bool`, `allow_flank_right: bool` — which wing corridors may be launched.
- `allow_flank_stage: bool` — whether mobile flankers may stage (`ClearWing -> PassWing`).
- `allow_flank_strike: bool` — whether staged flankers at `PassWing` may commit immediately to `FlankStrike` (separates staging from strike commitment for genuine Hammer-and-Anvil timing, paired with an explicit persisted `FormationPlan.poised` latch that starts `FormationPlan.flank_stage_ticks = 0` on first poised observation and increments by `decide_ticks` on subsequent poised ticks until `>= intent.flank_strike_wait_ticks`, so flankers wait the full patience interval after arrival and never wait forever).
- `allow_screen: bool` — whether wing threats trigger `ScreenFlank`.
- `release_reserves: bool` — global reserve commitment latch (monotonically irreversible via `FormationPlan.committed`).
- `support_max_dist_m: f32` — maximum anchor distance for `ReserveReinforce` (prevents one lone human formation charging across the map from commandeering the whole AI reserve).
- Resolved operational thresholds (`engage_m`, `hold_engage_m`, `hold_release_m`, `commit_loss`, `reinforce_ratio`, `reinforce_alive`, `reserve_follow_m`, `reserve_trail_m`, `flank_depth_m`, `screen_trigger_m`, `screen_exit_m`, `task_persist_ticks`).

## 2. Composition & Strength Assessment (`core/battle/ai_assess.pmr`)

### Four Separated Quantities (never conflated!)
1. **Geometric weight (`geo_weight`):** live headcount (`f32(snap_alive)`) — used for `build_battle_frame` centroids and `mean_line_along` reserve shadowing so elite cavalry never rotates the battle frame.
2. **Headcount / immutable casualty baseline (`line_start`, `snap_alive`):** unchanged authored non-reserve headcount for `commit_loss` attrition accounting.
3. **Estimated combat strength (`combat_power`):** bounded `melee::taken`-grounded per-`UnitKind` rating precomputed in `Commander.make` and summed across live `w.kind[agent]` during `build_tactical_snaps` (O(N), zero extra pass, accurately reflects mixed item sets, armour grades, shields, and captains):
   - Offensive effectiveness vs reference armour: `eff_dps = melee::taken(rules, unit.damage, ref_armour) / cooldown_s`
   - Defensive durability vs reference blow: `taken_in = melee::taken(rules, ref_damage, unit.armour)`; `durability = (unit.health / max(taken_in, 0.1)) / (ref_health / max(melee::taken(rules, ref_damage, ref_armour), 0.1))`
   - Shield & reach & mount modifiers (bounded content parameters in `ai.json:assessment`):
     `raw = sqrt(max(eff_dps / ref_dps, 0.05) * max(durability, 0.05)) * shield_mult * reach_mult * mount_mult`
     clamped to `[min_unit_power, max_unit_power]`.
   - Calibrated against `bench/trials` (`retainers-levies` ~1.78×, `without-shield` impact) on fixed-policy personas.
4. **AI-commandable resources (`commandable_power`, `commandable_mobile`, `has_left_flank`, `has_right_flank`):**
   - Counts only live formations with `formation.commander == world::AI_COMMANDER` and at least one live non-player soldier (excluding lone surviving/detached avatars per `B-WDA3IJZQTZNOHIOK`).
   - Distinguishes *observed friendly strength* (includes player formations, used for army balance & local force ratio) from *commandable manoeuvre strength* (used to verify whether `Envelopment` actually has AI-commandable mobile formations with verified corridors!).

### Hybrid Troop Affinities
- Optional `"affinity"` field on `Troop` in `content/battle/units.json`: `"neutral"` (default if omitted), `"anvil"`, `"shock"`, `"mobile"`. Unknown values fail closed at load.
- Physical eligibility (`mounted`, `max_speed`, formation `Manoeuvre`) is always derived from `UnitKind` and formation behaviour profile; affinity expresses tactical preference only where consumed by the 3 implemented plan families (`Anvil` favors `DefensiveCounter` & envelopment pin; `Shock` favors `DirectAssault`; `Mobile` pairs with `Squadron`/mounted for envelopment).

### Save-Safe Physical Contact Predicate & Symmetric Front Cohort
Because Layer 2 keeps held fighting formations in `Posture.Hold`, physical contact and tactical proximity are judged strictly from persisted `World` fields using coherent Formation-body geometry (`body_boxes`, excluding detached player avatars that stretch all-agent `target_boxes`, while keeping lone avatar-only enemy formations targetable when `ai_cnt == 0`):
- `form.posture == Posture.Engaged`, OR
- `(form.contact_ticks >= max(profile.contact_enter_ticks, 1) and form.no_contact_ticks == 0)`, OR
- `(body_nearest_enemy >= 0 and body_nearest_clear <= profile.contact_clear_m)`.
Avatar-only formations (`snap_ai_alive == 0`) remain observable and targetable but are excluded from coherent anvil/front contact counts (`has_usable_front`), protected-wing selection, distress, D5 fixed-neighbour pairing, and commandable mission claims. `front_power_ratio` compares total live `Capability.Line` combat power symmetrically on both sides (strictly separate from the immutable non-reserve `line_start` / `friendly_line_standing` casualty cohort).

## 3. Operational Plans, Phases & Personas (`core/battle/ai_plan.pmr`)

### Three Operational Plan Families (`PlanKind`)
1. **`Envelopment`** (unifies Hammer-and-Anvil and Double-Envelopment):
   - Hard feasibility: requires ≥ 1 AI-commandable mobile formation (`Capability.Mobile`) with a verified open flank corridor (`evaluate_flank_route`), respecting narrow fields like `coop.json`.
   - `WingMode.Both` requires ≥ 2 distinct AI-commandable mobile formations with independent feasible left and right corridors; degrades cleanly to `WingMode.Left` or `WingMode.Right` when only one wing is viable.
   - Supports both immediate envelopment (`flank_contact_eff == 0`, e.g. `audacious_warlord` / `envelop`) and contact-gated Hammer-and-Anvil (`flank_contact_eff > 0`: flankers stage to `PassWing` and wait until pinned front contact share reaches threshold or `Opening`/`Clash` strike patience elapses).
2. **`DefensiveCounter`**:
   - Positional defence, extended wing screening, deeper reserve patience, and counter-advance upon `Release` (effective combat strength advantage `>= release_strength_ratio` or enemy attrition) or bounded stalemate counter-advance timeout `counter_timeout_s` during `Clash` when `> 0` (`opening_timeout_s` governs `Opening -> Clash`; `0` preserves intentional stand-offs like `strike_apart`).
3. **`DirectAssault`**:
   - Early advance across the front with relaxed pace waiting (`sync_pace = false`) while **preserving** order-preserving lateral lane pairing and non-overlapping spacing; early reserve commitment; close wing screening.

### Three Battle Phases (`BattlePhase`) & Reserve Commitment
- **`Opening`**: initial staging/hold before main contact (or `opening_timeout_ticks`). Transitions to `Clash` on front contact (`front_contact_share > 0`), strength ratio `>= advance_strength_ratio`, or opening timeout (`> 0`).
- **`Clash`**: main operational execution of the active plan.
- **`Release`**: exploitation/counterattack phase triggered when friendly effective combat strength ratio exceeds `persona.release_strength_ratio`, or enemy front collapses (`enemy_line_standing == 0` with `enemy_line_start > 0`) — releases reserves and permits full exploitation/counterattack.
- **Global reserve commitment (`PlanIntent.release_reserves`)**: distinct from offensive `BattlePhase.Release` — triggered by `BattlePhase.Release`, by global attrition (`commit_loss_eff` reached on the immutable `line_start` cohort, committing reserves to reinforce/hold without forcing a battered `DefensiveCounter` or fixed `stand` garrison into a counterattack), or by the no-usable-front fallback (`not assess.has_usable_front` when an army is advancing, preventing all-reserve or avatar-only-front armies from stalling while preserving intentional stand-offs).

### Re-Planning, Hard Degradation & Task Reconciliation
- **Deterministic argmax** with fixed plan-order tie-breaking (`Envelopment`, `DefensiveCounter`, `DirectAssault`).
- **Hard infeasibility bypasses lock:** if `Envelopment` loses all viable AI-commandable mobile flankers or all corridors become infeasible on review, it immediately degrades to the best feasible alternative (`DirectAssault` or `DefensiveCounter`), never stranding the army.
- **Soft pivot hysteresis:** outside hard infeasibility, soft plan switches require `plan_age_ticks >= persona.min_plan_hold_ticks`, `pivots < persona.max_pivots`, and `best_score >= current_score + persona.pivot_margin`, evaluated only on `persona.review_ticks` (8–12 s, strictly longer than a ~6 s cavalry 90° wheel) or `review_pending` (set on actual `on_seat_handoff` or digest-mismatched `EditedContent` restore). `review_pending` schedules an immediate review without bypassing `min_plan_hold_ticks`, except when a live AI-commandable mobile formation was **newly acquired** since the previous operational review (tracked per formation via persisted `FormationPlan.reviewed_owned`, updated strictly on operational reviews) and its viable corridor itself flipped `Envelopment` from 0 feasible corridors to ≥ 1 (preventing casualties, unrelated reserve handoffs, no-op take/free round-trips, or edited-content reloads from bypassing the hold lock).
- **Authoritative assignments & selective task reconciliation:** operational `Assignment` (`None | FrontLine | FlankWing | Reserve`) is resolved before Phase D arbitration and directly constrains mission eligibility (with safety interrupts preserved). Layer 4 corridor feasibility projects the exact `Envelopment` `PlanIntent` (`project_envelopment_plan` + `PlanIntent.resolve`) and shares the exact pre-D4 non-flank retention, transit-stall, and flank-stage progression predicates (`reserve_reinforce_retained`, `evaluate_screen_retention`, `engage_sector_retarget_target`, `engage_sector_stays_assigned`, `evaluate_transit_b3`, `evaluate_flank_stage_b4`) with Reconciliation + Phase B1/B1b/B2/B3/B4/C so uncommitted contact-gated reserves, retained or combat-converted non-flank missions, review-boundary stall expiries, cleared or dead-target strikes, and same-decision `FlankStage -> FlankStrike` promotions agree 1:1 between corridor assessment and execution, while D4 runs both fresh constrained-first Hall augmenting-path rebalancing and retained-only 2-wing rebalancing when an authorized wing opens. Every decision reconciles retained flank missions against effective `PlanIntent` before rebuilding assignments (so a `FlankStrike` never coexists with an incompatible `Assignment`), converts active physical melee on invalidated, out-of-range (`support_max_dist_m`), or intercepted `ScreenFlank` missions into `EngageSector` against the actual pairwise contacting enemy (with confirmed body contact outranking stale `focus_enemy`) while preserving irreversible `committed` flags, and invalidates named `ScreenFlank` screens if their protected ally becomes avatar-only (`snap_ai_alive == 0`) while preserving self-anchored (`support_ally == -1`) screen hysteresis.

### Personas (`content/battle/ai.json`)
- **Adaptive (`adaptive: true`):**
  - `cautious_castellan` — defensive bias, patient staging/reserves, late commitment.
  - `calculating_marshal` — near-zero plan bias, composition- and geometry-led choice, responsive reassessment.
  - `audacious_warlord` — offensive & envelopment bias, early commitment (aggressive commitment bias), stubborn lock once committed.
- **Fixed-policy (`adaptive: false`):**
  - `stand` — pinned `defensive_counter` (`opening_timeout_s = 0` so `strike_apart` stays stationary, `bench/trials` `coop` west stays stable).
  - `assail` — pinned `direct_assault` (matches `coop` east for `bench/trials` and `spar`/`spectate`/`tiny`).
  - `envelop` — pinned `envelopment` (matches `tactical_flank` regression suite).

## 4. Save v17, Co-op & Benchmarks

- Bump `core/save/header.pmr` `VERSION = 16 -> 17` (coordinating cleanly atop `07042bd` `s-four-aims`).
- `ai::put` / `ai::get` / `ai::digest` persist per-side `SidePlan` (canonical inactive state when side has no AI persona, bounded age counters using `PLAN_TICK_CEILING` independent of `TACTICAL_TICK_CEILING`) and per-formation `Assignment` alongside existing `side_fwd` and `FormationPlan`.
- `EditedContent` restore validates intrinsic serialized-state invariants (including player-commanded and saved-inactive-side activity checks) fail-closed in both modes, rebuilds derived unit ratings, capabilities, tactical snapshots, and resolved `PlanIntent` from live content, reconciles incompatible `SidePlan`/`Assignment`/`FormationPlan` (including contact-gated `FlankStrike` and avatar-only/dead formations) without clearing `committed`, reconstructs `Assignment` with the exact same `assignment_for` rule as live execution, and sets `review_pending = true` on active sides.
- `bench/battle/main.pmr` adds dedicated `command (due)` and `command (review)` timing lines so 8–12 s review spikes are directly visible rather than buried in all-tick p99.
- `bench/net-hash/main.pmr` verifies `ai::digest(&commander)` alongside `world::digest(&w)` between 1t and 4t.
