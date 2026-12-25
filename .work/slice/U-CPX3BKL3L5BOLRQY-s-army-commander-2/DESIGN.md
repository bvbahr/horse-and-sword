# Design — Army Commander Slice 2 (`slice/s-army-commander-2`)

Extends Layer 4 (`core/battle/ai_assess.pmr`, `core/battle/ai_plan.pmr`) and Layer 3 (`core/battle/ai.pmr`) atop `D-W7372W4XQZPDEO6G` (`PlanIntent` boundary), `D-R2I3PI5SLS7CJUJK` (Fluid Formations `MarchMode.Lateral` + `has_target_facing` + `columns` reshaping), and `D-PQKRP7TP742ZRI5A` (Layer 1 soldier brains), with:

- **Zero wire changes** (no snapshot/lockstep/order protocol bump),
- **Zero simulation/Layer 2 changes** (`sim.pmr` and `company.pmr` untouched; `orders.pmr` adds only one pure read-only `predict_march_mode` helper shared with `decide_march_mode`, changing zero order application behavior),
- **Zero per-tick heap allocations** (all scratch buffers preallocated once in `Commander.make` or fixed stack arrays).

Revised to resolve every finding (`C1`–`C6`, `H1`–`H11`, `M1`–`M8`) from the read-only `gpt-6.3-astra (high)` architectural review before entering `execute`.

---

## 1. Frozen Initial Dynamic Reserve Cohort (`C5`, `C6`, `H8`, `H9`, `M1`, `M2`)

### Problem & Cohort Contract
In Slice 1, reserves come exclusively from scenario JSON (`group.reserve == true`). An army authored without reserve groups has zero operational reserve even under defensive or methodical personas (`cautious_castellan`, `calculating_marshal`). Re-designating reserves mid-battle would corrupt `line_start` casualty accounting (`commit_loss`) and irreversible `committed` semantics.

Slice 2 introduces a **one-shot frozen effective reserve cohort** established at opening activation and persisted verbatim in Save v21:

1. **Separated authored vs persisted effective cohort (`C5`)**:
   - `Commander.authored_reserve: Array[bool]` — immutable copy of `scenario.groups[i].reserve`.
   - `Commander.effective_reserve: Array[bool]` — persisted per formation in Save v21 and hashed in `ai::digest`. Initialized to `authored_reserve` in `Commander.make`, mutated **at most once** per side during tick-0 opening activation by `freeze_dynamic_reserves(...)`.
   - `is_reserve(commander, form_idx) -> bool` returns `commander.effective_reserve[form_idx]`.
   - Treating `effective_reserve` as the active battle's historical frozen cohort eliminates the `EditedContent -> re-save -> SameContent` contradiction (`C5`): authored reserve flags and persona reserve settings govern **opening-time selection** (and inactive sides), never invalidating an active battle's historical cohort after content edits!
2. **Opening-only freeze gate (`H9`)**:
   - `freeze_dynamic_reserves(side_idx)` runs **strictly when** `w.tick == 0 and not side_plan.active` (never on late-activated personas added mid-battle via `EditedContent`, and never after tick 0 even if a side had `enemy_standing == 0` at tick 0).
   - Also requires `counts.enemy_standing > 0`, `persona.adaptive`, `persona.dynamic_reserve_share > 0.0`, and (under Q1 recommended reserve-less-only policy) `authored_reserve_count(side_idx) == 0` — where `authored_reserve_count` counts **all** scenario-authored reserves on `side_idx`, including player-seat reserves.
   - Fixed-policy personas (`not adaptive`) enforce `dynamic_reserve_share == 0.0` fail-closed in `content.pmr`, preserving `coop`, `tactical_flank`, `strike_apart`, and `bench:trials` 100%.
3. **Immutable casualty baseline (`line_start`) & derived `roles`**:
   - `line_start[side]` is always the exact sum of `w.formations[i].member_count` over `w.formations[i].side == side and not effective_reserve[i]`.
   - `roles[i]` is always `role_for(capabilities[i], effective_reserve[i])`.
   - Both are recomputed once right after `freeze_dynamic_reserves(side)` and reconstructed identically in Stage 3 of `ai::get` after loading `effective_reserve`.
   - `enemy_line_start` / `enemy_line_standing` remain physical opposing `Capability.Line` headcounts (unaffected by enemy authored or dynamic reserves, `M1`).
4. **Zero opponent leakage (side-processing-order invariance, `M1`)**:
   - In `core/battle/ai_assess.pmr`, move `let is_reserve = reserves[form_idx]` strictly inside `if form.side == side_idx` so opposing formations' reserve state is never even read during assessment.
   - In `core/battle/ai.pmr` Step D5 (`enemy_indices`), replace `commander.roles[form_idx] == Role.Line` on `form.side != side_idx` with public scenario/physical truth: `commander.capabilities[form_idx] == ai_assess::Capability.Line and not commander.authored_reserve[form_idx]`.
   - Reversed side-processing order is verified by comparing per-formation decisions and persistent state (not order-buffer append order).
5. **Co-op seat budget & autonomous front-line safety floor (`H8`, Q7)**:
   - Under Q7 recommended (`unseated-only`), candidate eligibility, target power budget, and the autonomous front-line safety floor all exclude seat-bound formations (`form.seat >= 0`), so late-joining co-op players can never leave the AI commanding only a reserve:
     - Eligible candidates: `is_commandable(commander, w, i)`, `form.seat < 0`, `not effective_reserve[i]`, `not form_in_contact`, and `body_nearest_clear > exec.self_defense_m`.
     - Budget base: `unseated_power` = sum of `snap_power[i]` over live AI-commandable formations on `side_idx` with `form.seat < 0`.
     - **Autonomous front-line safety floor**:
       - Primary pool (`Capability.Line`): never freeze a candidate if doing so would leave fewer than `2` live coherent unseated non-reserve `Capability.Line` formations on `side_idx`.
       - Secondary fallback (all-cavalry armies with zero friendly `Capability.Line` formations): eligible `Capability.Mobile` formations, keeping at least `2` live coherent unseated non-reserve `Capability.Mobile` formations on `side_idx`.
6. **Geometry-first ranking with spearhead preservation & all-cavalry geometry (`M2`)**:
   - Compute `pool_front_along`, `pool_across_mid`, `pool_leftmost_idx`, and `pool_rightmost_idx` strictly over the active pool (`Capability.Line` for line armies, `Capability.Mobile` for all-cavalry armies) using a pure read-only frame projection.
   - **Spearhead preservation (`M2`)**: in the `Line` pool when `pool_count >= 3`, identify `protected_spearhead` using the exact same central-spearhead scoring rule as `SideAssessment.best_spearhead`. Tier 1 never strips `pool_leftmost_idx` or `pool_rightmost_idx`, and ranks all other interior candidates strictly ahead of `protected_spearhead` (allowing `protected_spearhead` only if `pool_count >= 4` and no other interior candidate exists, so a 3-block front never hollows out its central shock spearhead).
   - **Tier 0 (rear-deployed)**: candidates already behind the pool front by at least `exec.reinforce_gap_m` (`anchor_along <= pool_front_along - exec.reinforce_gap_m`), ordered by `anchor_along` asc, `abs(anchor_across - pool_across_mid)` asc, `form_idx` asc.
   - **Tier 1 (interior co-planar)**: non-extreme candidates ordered by `(if idx == protected_spearhead then 1 else 0)` asc, `abs(anchor_across - pool_across_mid)` asc, affinity (`Neutral < Shock < Anvil`), `abs(remaining_target - cand_power)` asc, `form_idx` asc.
   - **Stopping rule (`M3`)**:
     - `target_power = unseated_power * persona.dynamic_reserve_share`.
     - `hard_cap_power = unseated_power * min(persona.dynamic_reserve_share * exec.dynamic_reserve_overshoot_mult, exec.dynamic_reserve_max_share)` (content-driven: `overshoot_mult = 1.5`, `max_share = 0.35`).
     - Select greedily up to `exec.dynamic_reserve_max_count` (default `2`) while `selected_power < target_power`, skipping any candidate that would exceed `hard_cap_power` or violate the safety floor.
7. **Opening step-back policy (`Q2`, `C4`, `H3`, `H4`)**:
   - Per Astra Q2 recommendation, shipped default `exec.dynamic_reserve_stepback_m = 0.0` (dynamic reserves **Hold** in place by default; advancing armies naturally create separation ahead of them).
   - When a scenario or mod sets `exec.dynamic_reserve_stepback_m > 0.0` (or if the owner picks step-back enabled in Q2), a flush dynamic reserve on a non-advancing side uses the exact same persisted one-shot `RepositionState` state machine, `orders::predict_march_mode` guarantee, and Hold fallback specified in Section 2 below.

---

## 2. Guaranteed One-Shot Rearward Repositioning Contract (`C4`, `H3`, `H4`, `Q2`, `Q3`, `Q9`)

Both `RefusedFlank` oblique echeloning and optional dynamic-reserve opening step-back share ONE strict, non-kiting contract:

1. **Shared pure `orders::predict_march_mode` helper (`H3`)**:
   - Extract the mode decision in `core/battle/orders.pmr` into a shared pure helper:
     `pub fn predict_march_mode(w: *world::World, form_idx: int, goal_x: f32, goal_y: f32, requested_columns: int, has_facing: bool, raw_facing: f32) -> world::MarchMode`
   - Computes the exact post-reshape column count (`apply_reshape` semantics with `force_live = false`), canonicalizes `raw_facing`, checks `profile.lateral_shift_max_m > 0.0` (automatically ruling out `brawl`!), checks exact `dist2 <= lat_limit^2`, `facing_diff <= profile.lateral_max_turn_rad`, and `bearing_err` / `wheel_deadzone_rad`.
   - `orders::apply` calls the exact same core logic, guaranteeing zero divergence between prediction and execution with zero wire or behavioral change.
   - **Rule**: if `predict_march_mode(...) != world::MarchMode.Lateral`, **Hold** — never emit a speculative rearward march!
2. **Persisted `RepositionState` state machine (`C4`, `Q9`)**:
   - Added per formation in `FormationPlan`, persisted in Save v21, and hashed in `ai::digest`:
     ```text
     enum RepositionState { NotAttempted = 0, InTransit = 1, Done = 2, Aborted = 3 }
     ```
     plus `reposition_x: f32`, `reposition_y: f32`, `reposition_facing: f32` (canonically `0.0` whenever `reposition_state != InTransit`, validated on field + `[-pi, pi]` when `InTransit`).
   - **Scope (`Q9` recommended)**: once per formation per battle (`Done` and `Aborted` are terminal and never rearm across plan pivots, wing flips, stalls, or casualties).
   - **Transition `NotAttempted -> InTransit` (single latched world destination)**:
     1. Formation is eligible (`Task.RefusedHold` with `anchor_along > main_front_along - intent.refused_echelon_m + exec.arrive_tol_m`, OR dynamic reserve with `exec.dynamic_reserve_stepback_m > 0.0`, `not intent.advancing`, flush in front line),
     2. `not form_in_contact` and `not commander.stalled_this_tick[form_idx]`,
     3. **1 Hz closing-speed threat budget (`H4`)**: `body_nearest_clear > intent.hold_engage_m + step_m + exec.reposition_threat_margin_m` (default `12.0 m` in `content/battle/ai.json`, covering worst-case enemy approach across one 1 Hz decision interval),
     4. Compute bounded step `step_m = min(want_step, min(max_step_m, post_reshape_lat_limit * 0.95))` (0.95 safety factor avoids boundary `dist2 > lat_limit^2` after frame conversion or field clamping) and confirm `step_m > exec.arrive_tol_m`,
     5. Project & clamp `pt = clamp_anchor(w, margin, frame_to_world(&frame, anchor_along - step_m, anchor_across))`; confirm world move distance `hypot2(pt.x - form.x, pt.y - form.y) > exec.arrive_tol_m`,
     6. Verify `footprint_fits_on_field` at `pt` facing `axis_heading` AND `flank_segment_clear` against all other live friendly formations (inflated by `foot_half_w`),
     7. Verify `orders::predict_march_mode(w, form_idx, pt.x, pt.y, cols, has_facing = true, raw_facing = axis_heading) == world::MarchMode.Lateral`,
     8. If all pass: latch `reposition_state = InTransit`, `reposition_x = pt.x`, `reposition_y = pt.y`, `reposition_facing = math32::wrap_angle(axis_heading)` and emit `Aim.March(pt.x, pt.y, columns = cols, has_facing = true, facing = reposition_facing)` with `hold_on_arrive = true`. Otherwise stay in `Hold` (never issuing a rearward `Wheel`).
   - **Revalidation while `InTransit` (destination NEVER recomputed!)**:
     1. Abort permanently (`InTransit -> Aborted`, clearing `reposition_{x,y,facing}`) if: `form_in_contact`, OR `body_nearest_clear <= intent.hold_engage_m + exec.reposition_threat_margin_m`, OR `commander.stalled_this_tick[form_idx]` (via `evaluate_transit_b3`!), OR lost `RefusedWing`/`Reserve` eligibility, OR path to `(reposition_x, reposition_y)` is now blocked by a friendly body, OR player took command (`on_seat_handoff`).
     2. Complete permanently (`InTransit -> Done`, clearing `reposition_{x,y,facing}`) and emit `Aim.Hold` when `anchor_dist(w, form_idx, reposition_x, reposition_y) <= exec.arrive_tol_m` AND `(form.held or abs(math32::wrap_angle(form.heading - reposition_facing)) <= max(0.15, profile.wheel_deadzone_rad))` (fixing `H3` modded wheel deadzone!).
     3. Continue transit: if `form.ordered and form.march_mode == MarchMode.Lateral and hypot2(form.goal_x - reposition_x, form.goal_y - reposition_y) <= 0.05` and width/facing match, `emit_order` deduplicates cleanly without relatching `Wheel`; if a fresh issue is needed, require `orders::predict_march_mode(...) == MarchMode.Lateral` else transition to `Aborted` and `Hold`.
3. **Honest 1 Hz contact guarantee (`H4`)**:
   - Because Layer 3 runs at 1 Hz (`decide_ticks = 60`) and Layer 2 (`company.pmr`) is out of scope, the exact guarantee is: never issue or renew rearward movement during known contact or self-defense, enforce a conservative closing-speed + 1 Hz cadence threat margin (`reposition_threat_margin_m`), revalidate every decision tick, and abort permanently on contact or approaching threats. Literal zero sub-second withdrawal frames on unexpected mid-second contact would require Layer 2 changes outside Slice 2.

---

## 3. Extended Operational Plan Families (`PlanKind`)

Append two new plans in fixed deterministic tie-break order:
```text
PlanKind { Envelopment = 0, DefensiveCounter = 1, DirectAssault = 2, RefusedFlank = 3, CenterBreakthrough = 4 }
```
Fixed-policy personas (`not adaptive`) bypass `choose_opening_plan` (`M4`) and fail-closed reject `default_plan in {RefusedFlank, CenterBreakthrough}` in `content.pmr` until fixed fallback semantics are explicitly specified.

### 3.1 `PlanKind.RefusedFlank` (`H1`, `H5`, `H7`, `H10`, `M3`)

1. **Signed Wing Assessment & Post-`set_corridors` Resolution (`H10`, `M3`)**:
   - In `SideAssessment.build`:
     - Compute `across_mid` over live coherent friendly non-reserve formations (fallback `0.0`).
     - Partition live coherent friendly non-reserve power and live enemy power into Left (`across < across_mid`, tie-break lower index) and Right (`across >= across_mid`).
     - Compute signed physical wing balance in `[-1.0, +1.0]` using the same sign convention as wing indices (`-1` = Left, `+1` = Right):
       `phys_wing_advantage = clamp(friendly_right_share - enemy_right_share, -1.0, 1.0)` (note: `R_f - R_e == -(L_f - L_e)`).
     - Also expose `commandable_front_lines: int` (live AI-commandable non-reserve `Capability.Line` formations).
   - In `SideAssessment.set_corridors` (after corridor projection):
     - Preserve exact `0` symmetry on `preferred_wing` (`-1`, `0`, or `+1`): when `left_ok and right_ok` on dual-corridor flexible mobile formations, sum their `anchor_across`; if `abs(sum) <= 0.5`, set `preferred_wing = 0` (truly symmetric!), else sign of `sum`.
     - Compute single-corridor bias ONCE (never double-counted!):
       `corridor_bias = if feasible_right and not feasible_left then +weights.single_corridor_wing_bonus else if feasible_left and not feasible_right then -weights.single_corridor_wing_bonus else 0.0`.
     - `wing_advantage = clamp(phys_wing_advantage + corridor_bias, -1.0, 1.0)`.
     - `wing_asymmetry = abs(wing_advantage)` (strictly in `[0.0, 1.0]`).
     - `preferred_main_wing = if wing_advantage < -weights.wing_tie_band then -1 else if wing_advantage > weights.wing_tie_band then 1 else 0`.
2. **Feasibility, Wing Selection & Hysteresis (`H7`, `H10`)**:
   - Hard feasible iff `commandable_front_lines >= 2`.
   - **Immediate hard-infeasibility trigger (`H7`)**: on every tactical decision tick, BEFORE computing `need_review` / corridor projection, if an active adaptive `RefusedFlank` has `commandable_front_lines < 2`, set `side_plan.review_pending = true` so immediate degradation runs on this tick and `clamp(..., 1, n - 1)` is never invoked with `n < 2`.
   - `SidePlan.wing_mode` stores the **main-effort (attacking) wing**: strictly `WingMode.Left` or `WingMode.Right`. The refused wing is `-main_wing`.
   - Initial wing selection: `preferred_main_wing` if non-zero; else seeded draw (`OPENING_WING_DOMAIN`) if `w.tick == 0 and not was_active and opening_variety_margin > 0.0`; else `WingMode.Left`.
   - Review hysteresis while already in `RefusedFlank`: retain current `wing_mode` (sign `cur_sign in {-1, +1}`) unless `-cur_sign * assess.wing_advantage >= weights.refused_wing_flip_margin`. A seeded single-wing choice on a symmetric battlefield (`wing_advantage == 0.0`) is preserved on subsequent reviews! (Same symmetric preservation applies to single-wing `Envelopment` when `preferred_wing == 0`.)
3. **Scoring (`M3`)**:
   - `mild_deficit = clamp(1.0 - assess.strength_ratio, 0.0, weights.refused_deficit_cap)` (default `0.35` in `content/battle/ai.json`).
   - `refused_score = assess.wing_asymmetry * weights.wing_asymmetry_weight + mild_deficit * weights.outnumbered_refused_weight + persona.bias_refused_flank` (note: single-corridor advantage is already reflected cleanly inside `wing_asymmetry` without double-counting!).
4. **`PlanIntent`, Pre-Phase-B Provisional Refused Mask & Formation-Specific Advance Policy (`H5`, `M3`)**:
   - Append `Assignment.RefusedWing` after `Assignment.Reserve` and `Task.RefusedHold` after `Task.FlankStrike`.
   - `PlanIntent` exposes `refused_wing: int` (`-1` or `+1` when `RefusedFlank` and `phase != Release`, else `0`), `refused_wing_share: f32` (so Layer 3 never reads `PlanSpec` directly, `M3`), and `refused_echelon_m: f32`.
   - Flanking (`allow_flank_left`/`allow_flank_right`) is authorized **only on the main-effort wing** (`wing_mode`); mobile units on the refused wing remain eligible for `ScreenFlank`.
   - **Pre-Phase-B `refused_mask` (`H5`)**: right after `PlanIntent.resolve` and BEFORE Reconciliation / Phase B1 / B2 / C:
     - When `intent.refused_wing != 0` and `commandable_front_lines >= 2`: sort live AI-commandable non-reserve `Capability.Line` formations outermost on `intent.refused_wing` first (`intent.refused_wing * anchor_across + (if prev_assignment == RefusedWing then exec.refused_membership_hysteresis_m else 0.0)` descending, tie-break lowest index) and mark the first `refused_count = clamp(int(floor(f32(n) * intent.refused_wing_share)), 1, n - 1)` formations in preallocated `commander.refused_mask`.
   - **Shared `form_advancing(intent, is_refused) -> bool`** (`intent.advancing and not is_refused`):
     - Used consistently in Reconciliation, Phase B2 (`AdvanceLine` invalidated if refused; `RefusedHold` invalidated if not refused), `engage_sector_stays_assigned` (refused blocks never chase distant targets!), Phase C, and Step D5!
     - Physical melee remains authoritative: contacting refused blocks fight cleanly in `Task.EngageSector` without withdrawing.
     - When `BattlePhase.Release` fires, `intent.refused_wing` becomes `0`, clearing `refused_mask` and promoting all refused blocks to `FrontLine` sweep.
5. **Single-Advancer Fixed-Neighbour Lane Protection (`H1`)**:
   - Extend Step D5 pairing and fixed-neighbour lane separation from `adv_count >= 2` to **`adv_count >= 1 and (adv_count >= 2 or line_count > adv_count)`** (whenever at least one fixed `Role.Line` neighbour exists, including the smallest 2-block `RefusedFlank` where 1 block advances beside 1 refused block!).
   - Order emission consumes `paired_enemy` / `adv_step_across` / `line_want_cols` under the exact same condition, gating pace-waiting `Hold` strictly on `adv_count >= 2 and intent.sync_pace`.
   - Note: `line_min_sep` prevents worsening existing crowding and enforces full clearance whenever formations start non-overlapping.

### 3.2 `PlanKind.CenterBreakthrough` (`C1`, `C2`, `C3`, `H2`, `H6`, `H7`, `M3`, `Q6`)

1. **Assessment (`SideAssessment`, `M3`)**:
   - `best_spearhead: int` — deterministic central live AI-commandable non-reserve `Capability.Line` formation (`-1` if none), minimizing:
     `abs(anchor_across - across_mid) / max(line_span_m, 1.0) - (if affinity == Shock then weights.spearhead_shock_bonus else 0.0) - weights.spearhead_power_weight * clamp(snap_power / max(mean_line_power, 0.001) - 1.0, -0.5, 0.5)`, tie-break lowest index.
   - `commandable_ready_reserves: int` — live AI-commandable `effective_reserve` formations on `side_idx` available for breakthrough entry (uncommitted OR unassigned `Assignment.Reserve` with no active non-breakthrough combat/screen mission and within `exec.support_max_dist_m` of `best_spearhead`, plus current `echelon_form` if live & commandable).
   - `commandable_any_reserves: int` — all live AI-commandable `effective_reserve` formations on `side_idx`.
   - `center_power_ratio: f32` (`M3`) — ratio of friendly central power (live coherent friendly `Line` formations with `abs(anchor_across - across_mid) <= weights.center_lane_half_width_m` OR `best_spearhead`, plus ready reserve power) to opposing central `Line` power within `weights.center_lane_half_width_m` of `across_mid` (fallback `enemy_front_power`, then `enemy_power`), with score contribution bounded via `clamp(center_power_ratio - 1.0, 0.0, weights.center_power_bonus_cap)`.
2. **Persisted `SidePlan` Fields & Enter-vs-Continue Feasibility (`C2`, `C3`, `H7`)**:
   - `SidePlan` adds three persisted, digested fields:
     - `focus_form: int` (`-1` for non-breakthrough; retained central spearhead for `CenterBreakthrough`),
     - `echelon_form: int` (`-1` for non-breakthrough or unassigned; single persisted primary breakthrough reserve for `CenterBreakthrough`),
     - `breach_ticks: int` (`0`..`TACTICAL_TICK_CEILING`; breach-memory window set to `exec.breakthrough_breach_window_ticks` when the spearhead defeats/weakens a center blocker so exploitation persists after melee contact expires!).
   - **Enter vs Continue feasibility (`H7`)**:
     - To **enter** `CenterBreakthrough`: requires `commandable_front_lines >= 1` AND `commandable_ready_reserves >= 1` (preventing entry when the only reserve is fighting/screening far away!).
     - To **continue** an active `CenterBreakthrough`: requires `commandable_front_lines >= 1` AND (`commandable_ready_reserves >= 1` OR (`echelon_form >= 0` live AI-commandable `effective_reserve`) OR (`breach_ticks > 0` and `commandable_any_reserves >= 1`)).
   - **Every-tick hard-infeasibility & focus/echelon maintenance (`H7`, `H6`)**:
     - Before `need_review`/corridors: if active adaptive `CenterBreakthrough` fails continuation feasibility, set `side_plan.review_pending = true`.
     - Every decision tick while `plan == CenterBreakthrough`:
       - If `focus_form` is dead, uncommandable, player-owned, or ineligible -> immediately re-elect `focus_form = assess.best_spearhead` AND invalidate any `BreakthroughExploit` / `ReserveReinforce` referencing the stale `focus_form` (clearing its engagement latch too, `H6`).
       - If `echelon_form` is dead, uncommandable, or ineligible -> clear `echelon_form = -1`; when `-1`, elect the single closest eligible unassigned `Assignment.Reserve` formation (preferring `Line`/`Shock`, tie-break lowest index) and retain it deterministically (`C2`) so two reserves never converge on one lane.
       - `on_seat_handoff` immediately clears `focus_form` / `echelon_form` if that formation changes commander and sets `review_pending = true`.
3. **Scoring**:
   - `breakthrough_score = assess.friendly_shock_share * weights.center_shock_weight + clamp(assess.center_power_ratio - 1.0, 0.0, weights.center_power_bonus_cap) * weights.center_power_weight + (if wing == WingMode.None then weights.narrow_field_breakthrough else 0.0) + weights.echelon_reserve_bonus + persona.bias_center_breakthrough`.
4. **Centralized Intent-Aware Width Resolution (`H2`)**:
   - Single helper `resolved_columns_for(commander, w, side_idx, form_idx, target_enemy, exec, intent, in_contact, max_half_w) -> int` used across ALL order paths (Phase C `EngageSector`, Step D5 close-combat `EngageSector`, `HoldLine`, `AdvanceLine`, singleton fallback, `RefusedHold`, `BreakthroughExploit`):
     1. If `in_contact`: return `0` (never widen on contact!).
     2. If `form_idx == intent.spearhead_form` and `intent.breakthrough_column_share > 0.0`: compute `deep_cols = world::clamp_columns(w, form_idx, max(1, int(round(f32(base_shape_columns) * intent.breakthrough_column_share))))`. Compare against live `cur_cols = max(form.columns, 1)`: return `deep_cols` ONLY if `deep_cols < cur_cols`, else `0` (never widening a casualty-compacted formation!).
     3. Otherwise for unengaged `Role.Line`: run `desired_line_columns` with `max_half_w` using **prospective** widths of ALL adjacent `Role.Line` peers (computing spearhead `prosp_half_w` first so neighbours see its actual deepened width), restoring intentionally narrowed columns only when `room_cols` allows and `cur_cols >= cur_ord`.
5. **Directional Center-Lane Query (`C3`)**:
   - Pure helper `assess_breakthrough_lane(commander, w, frame, side_idx, spearhead_idx, echelon_idx, exec, intent) -> BreakthroughLane`:
     - Corridor lateral band `[spear_acr - lane_hw, spear_acr + lane_hw]` where `lane_hw = max(foot_half_w[spear], foot_half_w[ech]) + exec.breakthrough_lane_clear_m`, forward depth band `[along_lo[spear], along_hi[spear] + exec.breakthrough_lane_depth_m]`.
     - Scans all live enemy formations intersecting both intervals (NOT `contact_target_for`!):
       - **`OccupiedHealthy`**: blocking enemy stands in the center lane with `alive_frac > intent.breakthrough_exploit_alive` (no `local_ratio <= 1.25` shortcut!).
       - **`WeakenedShoulder`**: closest center blocker is engaged with `spearhead` and weakened (`alive_frac <= intent.breakthrough_exploit_alive`), AND a left (`-1`) or right (`+1`) shoulder waypoint at `(along_hi[spear], spear_acr + side * (prosp_half_w[spear] + foot_half_w[ech] + exec.line_neighbor_gap_m))` passes `footprint_fits_on_field` AND swept `flank_segment_clear` against all friendly bodies (including prospective spearhead OBB) and non-target enemies!
       - **`OpenGap`**: zero live enemy `Capability.Line` blockers occupy the center lane (and either `breach_ticks > 0` or a valid rear/inner-flank exploitation target exists beyond the line) AND a verified clear path (direct gap or shoulder bypass clearing the spearhead's prospective OBB and all friendly bodies) reaches the breach!
     - Whenever a center blocker contacting `spearhead` weakens (`<= breakthrough_exploit_alive`) or dies, refresh `side_plan.breach_ticks = exec.breakthrough_breach_window_ticks` (decremented by `decide_ticks` each tick) so exploitation remains reachable after `form_in_contact(spearhead)` ends.
6. **Mission Availability (`C1`) & Congestion-Free `Task.BreakthroughExploit` Admission (`C2`, `Q6`)**:
   - Append `Task.BreakthroughExploit` after `Task.RefusedHold` (never mutating or reusing raw `compute_reinforce_order` for breakthrough!).
   - **C1 Fix (Step D2b availability)**: after D1 (flank screening) and D2 (ally crisis reinforcement), Step D2b operates on the single elected `echelon_form` (or elects one) from any unassigned, non-stalled, commandable `effective_reserve` still carrying `Assignment.Reserve` — **regardless of `committed`** (explicitly including reserves globally committed by `release_reserves`/`commit_loss` or returning from a finished D1/D2 mission within `support_max_dist_m`)!
   - **Prospective Rear-OBB Shadowing (`C2`)**: while `OccupiedHealthy` or no verified shoulder/gap route is clear, `echelon_form` stays staged in `Task.ReserveHold`:
     - Uses prospective spearhead rear depth (`spear_rear_along = min(along_lo[spear], anchor_along[spear] - prosp_spear_depth)`) to compute shadow anchor at `(spear_rear_along - intent.reserve_trail_m, anchor_across[spear])`.
     - **Edge-collapse & swept-approach guards (`C2`)**: verifies the clamped shadow point keeps `>= exec.reinforce_gap_m` clearance from the spearhead's prospective OBB AND `flank_segment_clear` clears every friendly body along the approach; otherwise **Holds** cleanly in place (zero rear-ending, zero crossing through allies!).
   - **Verified Admission (`C2`, `Q6`)**: on `WeakenedShoulder` or `OpenGap` with a verified clear route:
     - Marks `committed = true`, assigns `Task.BreakthroughExploit` (`support_ally = spearhead_form`, `target_enemy = exploit_target`, `wing = -1 | 0 | 1`, `has_stage = true` at the verified shoulder/breach waypoint).
     - Marches strictly to the verified waypoint via `Aim.March` (never prematurely triggering `Aim.Engage` merely because `body_clear <= intent.engage_m` while the spearhead sits between echelon and enemy!).
     - Transitions to `Aim.Engage` ONLY upon self-contact (`form_in_contact`) OR arrival at the verified shoulder/breach waypoint (`anchor_dist <= arrive_tol_m`) with direct segment to `target_enemy` clearing the spearhead OBB!
     - Revalidated every tick (B1 self-defense, B2 target/spearhead/plan validity, B3 transit stall -> clears cleanly instead of wedging behind allies!).
7. **Corridor Projection Parity (`H6`)**:
   - `project_envelopment_plan` sets `focus_form = -1`, `echelon_form = -1`, `breach_ticks = 0` so `env_intent.spearhead_form == -1` (a hypothetical `Envelopment` pivot NEVER inherits breakthrough exemptions!).
   - In corridor projection:
     - `Task.BreakthroughExploit` immediately evaluates as non-retained under `env_intent` (`plan == Envelopment`), returning the mobile reserve to the fresh corridor pool (after B1 contact/self-defense check).
     - `Task.ReserveHold` evaluates `evaluate_transit_b3` whenever `has_stage` or `reposition_state == InTransit` so B3 stall outcomes match Phase B3 1:1.
     - `Task.RefusedHold` is `Capability.Line`-only (never mobile) and excluded cleanly.
   - Differential regression covers expired persistence, zero distress, focus change, B3 expiry, and breakthrough-to-envelopment pivot on the same review tick.

---

## 4. Optional Deterministic Seeded Opening Variety (`H9`, `M4`, `M5`, `Q4`)

- **One-shot gate (`H9`, `M4`)**: runs ONLY when `w.tick == 0 and not was_active and persona.adaptive and persona.opening_variety_margin > 0.0`.
  - Fixed-policy personas bypass `choose_opening_plan` completely and require `opening_variety_margin == 0.0` fail-closed.
  - All subsequent periodic reviews, soft pivots, hard degradations, and late-activated edited personas use pure deterministic `best_feasible_plan(&scores)`.
- **Pure integer SplitMix64 mixing (`M5`)**:
  - `Commander.scenario_seed: u64` from `battle.scenario.seed`.
  - `mix64(x: u64) -> u64` using `wrapping_add` / `wrapping_mul` / shifts / XOR (matching `core/battle/melee.pmr:254-267`).
  - Domain tags: `OPENING_PLAN_DOMAIN = 0x504c414e5f4f504e` (`"PLAN_OPN"`), `OPENING_WING_DOMAIN = 0x57494e475f4f504e` (`"WING_OPN"`).
  - Collects every feasible `slot` in fixed enum order `0..#enum_count(PlanKind)` with `scores.score[slot] >= best_score - persona.opening_variety_margin` into stack `[#enum_count(PlanKind)]int`; if `cand_count > 1`, selects `cands[int(mix64(seed ^ domain ^ wrapping_mul(u64(side_idx) + 1, 0x9e3779b97f4a7c15)) % u64(cand_count))]`.
  - Symmetric wing tie-break uses `OPENING_WING_DOMAIN` when `preferred_main_wing == 0` (`RefusedFlank`) or `preferred_wing == 0` (single-wing `Envelopment` with both corridors feasible individually).
- **Shipped default (`Q4` recommended)**: `0.0` initially across all personas until 5-plan score scales are calibrated by seed sweeps; opt in per adaptive persona once calibrated (and tested thoroughly with non-zero margins in unit/seed-sweep/determinism tests!).

---

## 5. Content Schema (`content/battle/ai.json`), Save v21 & Performance

### 5.1 Content Parameters (`content/battle/ai.json`, Fail-Closed Validated, `M3`)
- `execution` adds:
  - `dynamic_reserve_max_share: f32` (`0.35`, `[0.0, 0.5]`)
  - `dynamic_reserve_overshoot_mult: f32` (`1.5`, `[1.0, 3.0]`)
  - `dynamic_reserve_max_count: int` (`2`, `[0, 8]`)
  - `dynamic_reserve_stepback_m: f32` (`0.0` default per Q2, `[0.0, 50.0]`)
  - `reposition_threat_margin_m: f32` (`12.0`, `[0.0, 50.0]`)
  - `refused_membership_hysteresis_m: f32` (`2.0`, `[0.0, 20.0]`)
  - `breakthrough_lane_clear_m: f32` (`2.0`, `[0.0, 20.0]`)
  - `breakthrough_lane_depth_m: f32` (`40.0`, `[5.0, 150.0]`)
  - `breakthrough_breach_window_ticks: int` (`300`, `[0, 1800]`)
- `assessment` adds:
  - `wing_tie_band: f32` (`0.02`, `[0.0, 0.25]`)
  - `wing_asymmetry_weight: f32` (`1.2`, `[0.0, 10.0]`)
  - `outnumbered_refused_weight: f32` (`1.1`, `[0.0, 10.0]`)
  - `refused_deficit_cap: f32` (`0.35`, `[0.0, 1.0]`)
  - `single_corridor_wing_bonus: f32` (`0.20`, `[0.0, 1.0]`)
  - `refused_wing_flip_margin: f32` (`0.25`, `[0.0, 2.0]`)
  - `center_shock_weight: f32` (`1.0`, `[0.0, 10.0]`)
  - `center_power_weight: f32` (`0.9`, `[0.0, 10.0]`)
  - `center_power_bonus_cap: f32` (`1.0`, `[0.0, 5.0]`)
  - `center_lane_half_width_m: f32` (`24.0`, `[2.0, 120.0]`)
  - `spearhead_shock_bonus: f32` (`0.25`, `[0.0, 2.0]`)
  - `spearhead_power_weight: f32` (`0.10`, `[0.0, 2.0]`)
  - `narrow_field_breakthrough: f32` (`0.30`, `[0.0, 5.0]`)
  - `echelon_reserve_bonus: f32` (`0.25`, `[0.0, 5.0]`)
- `plans` grows from 3 to 5 typed entries (`envelopment`, `defensive_counter`, `direct_assault`, `refused_flank`, `center_breakthrough`), each adding:
  - `refused_wing_share: f32` (`0.45` on `refused_flank`, `0.0` else; `(0.0, 0.5]` iff `RefusedFlank`),
  - `refused_echelon_m: f32` (`18.0` on `refused_flank`, `0.0` else; `(0.0, 60.0]` iff `RefusedFlank`),
  - `breakthrough_column_share: f32` (`0.75` on `center_breakthrough`, `0.0` else; `(0.0, 1.0]` iff `CenterBreakthrough`),
  - `breakthrough_exploit_alive: f32` (`0.70` on `center_breakthrough`, `0.0` else; `(0.0, 1.0]` iff `CenterBreakthrough`).
- `personas` adds:
  - `bias_refused_flank: f32` (`[-5.0, 5.0]`),
  - `bias_center_breakthrough: f32` (`[-5.0, 5.0]`),
  - `dynamic_reserve_share: f32` (`[0.0, 0.5]`; fail-closed `== 0.0` when `not adaptive`, `<= execution.dynamic_reserve_max_share`; `0.0` on `audacious_warlord` per Q5),
  - `opening_variety_margin: f32` (`[0.0, 5.0]`; fail-closed `== 0.0` when `not adaptive`; `0.0` default per Q4),
  - Fixed-policy personas fail-closed reject `default_plan in {RefusedFlank, CenterBreakthrough}` (`M4`).

### 5.2 Save v21 Staged Reader & Complete Structural Invariants (`C5`, `C6`, `H11`, `Q8`)
`core/save/header.pmr` bumps `VERSION = 20 -> 21`.

- **Persisted & Digested (`ai::put`, `ai::get`, `ai::digest`)**:
  - Per side: existing fields + `focus_form: i32`, `echelon_form: i32`, `breach_ticks: i32`.
  - Per formation: existing fields + `effective_reserve: flag`, `reposition_state: i32`, `reposition_x: f32`, `reposition_y: f32`, `reposition_facing: f32`.
- **Staged `ai::get` pipeline (`C6`)**:
  1. **Decode & intrinsic-validate** all side and formation records into preallocated scratch buffers (finite unit forward axis, enum/range bounds, canonical inactive checks, `reposition` canonical zero-when-not-`InTransit` and on-field/finite checks, player-commanded & inactive-side zero-task/assignment checks — enforced in BOTH `SameContent` and `EditedContent`!).
  2. **Establish `effective_reserve` cohort (`C5`, `Q8`)**:
     - `SameContent` (`not edited`): inactive side MUST satisfy `loaded_reserve[i] == authored_reserve[i]`; active side accepts `loaded_reserve[i]` as its frozen historical cohort.
     - `EditedContent` (`edited`): active AI side with persona preserves `loaded_reserve[i]` verbatim (keeping `line_start` immutable); inactive side or side whose persona was removed resets `effective_reserve[i] = authored_reserve[i]`.
  3. **Rebuild derived state**: `roles[i] = role_for(capabilities[i], effective_reserve[i])` and `line_start[side]` from `not effective_reserve[i]`.
  4. **Pure read-only assessment reconstruction (under `edited`)**: split `build_battle_frame` into pure read-only `project_into_frame` (never mutating `side_fwd`) and `advance_battle_axis` (live `decide_side` only); run `build_tactical_snaps`, `project_into_frame`, and `SideAssessment.build` using the established `effective_reserve` and rebuilt `line_start`.
  5. **Validate (`not edited`) OR reconcile (`edited`) (`H11`)**:
     - `Envelopment`: `wing_mode in {None, Left, Right, Both}` (`None` if `not env_enabled`), `focus_form == -1`, `echelon_form == -1`, `breach_ticks == 0`.
     - `RefusedFlank`: `wing_mode in {Left, Right}`, `focus_form == -1`, `echelon_form == -1`, `breach_ticks == 0`.
     - `CenterBreakthrough`: `wing_mode == None`; `focus_form` is either `-1` (requiring `review_pending == true` on an active side!) OR valid index on `side_idx`, `Capability.Line`, `not effective_reserve`, `commander == AI_COMMANDER` (tolerating `snap_alive == 0` when the spearhead died between decision ticks!); `echelon_form` is `-1` OR valid index on `side_idx`, `effective_reserve`, `commander == AI_COMMANDER`.
     - `DefensiveCounter` / `DirectAssault`: `wing_mode == None`, `focus_form == -1`, `echelon_form == -1`, `breach_ticks == 0`.
     - `FlankStage`/`FlankStrike`: requires `is_mobile`, `Assignment.FlankWing`, `plan_spec.flank_enable`, and wing allowed by `side_plan.wing_mode` for BOTH `Envelopment` AND `RefusedFlank`!
     - Bidirectional task/assignment checks: `Assignment.RefusedWing` requires `not is_res`, `Capability.Line`, `plan == RefusedFlank`, `phase != Release`, and task in `{None, RefusedHold, EngageSector}`; `Task.RefusedHold` requires `Assignment.RefusedWing`, `target_enemy == -1`, `support_ally == -1`, `wing == 0`; `Task.ReserveHold` requires `is_res`, `Assignment.Reserve`, and (`not committed` OR (`plan == CenterBreakthrough` and `form_idx == echelon_form`)); `Task.BreakthroughExploit` requires `plan == CenterBreakthrough`, `is_res`, `committed`, `Assignment.Reserve`, `form_idx == echelon_form`, valid opposing `target_enemy`, `wing in {-1, 0, 1}`.
     - `reposition_state == InTransit` requires `commander == AI_COMMANDER` and (`task == RefusedHold` or (`task == ReserveHold` and `is_res` and `not committed`)); inactive side requires `reposition_state == NotAttempted`.
     - Matching-digest `EditedContent` keeps `edited == false` (strict no-op).
  6. **Post-reconciliation guarantee (`C5`)**: every `EditedContent` result satisfies all `SameContent` invariants, proven by a mandatory `EditedContent restore -> immediate re-save -> SameContent restore` regression matrix across fixed-persona edit, zero-share edit, added/removed authored reserve, and disabled-plan edit.

### 5.3 Performance Discipline (`M8`)
- All new scratch buffers (`refused_mask`, `refused_slots`, `cand_indices`, `scratch_loaded_*`) are preallocated once in `Commander.make` (zero per-tick heap allocations).
- Performance numbers remain strictly provisional until measured on quiet `deb15.lan` across: (1) worst-case opening dynamic reserve allocation on a reserve-less 128-formation battle, (2) refused-wing sorting & single-advancer lane deconfliction, (3) blocked breakthrough echelon evaluation, and (4) forced hard-infeasibility review ticks.

---

## 6. Owner Design Decisions (Confirmed via `dert` Sheet Before `execute`)

All 9 questions (`Q1`–`Q9`, consolidating our original 5 + Astra's 4 additions) are published on the `dert` review sheet alongside the archived `gpt-6.3-astra (high)` review:

1. **Q1 — Authored reserves**: reserve-less armies only (counting authored seat reserves) [Recommended] vs top-up toward `dynamic_reserve_share`.
2. **Q2 — Dynamic opening step-back**: Hold by default (`dynamic_reserve_stepback_m = 0.0`), mechanism content-gated [Recommended] vs enable ~18 m one-shot lateral step-back by default.
3. **Q3 — `RefusedFlank` positioning**: one-shot bounded lateral step + Hold (with persisted `RepositionState` latch, `orders::predict_march_mode`, and 1 Hz threat margin) [Recommended] vs Hold-only at spawn.
4. **Q4 — Opening variety default**: `0.0` initially, opt in per adaptive persona after 5-plan seed-sweep calibration [Recommended] vs subtle `0.12–0.15` on adaptive personas immediately.
5. **Q5 — `audacious_warlord` dynamic reserve share**: `0.0` initially [Recommended] vs `0.20–0.25`.
6. **Q6 — `CenterBreakthrough` against an intact occupied center**: deepened spearhead + disciplined staged second echelon waiting for a verified gap or clear shoulder [Recommended] vs massed shove accepting friendly congestion.
7. **Q7 — Co-op vacant seat budget**: permanently unseated AI resources only (`seat < 0`) [Recommended] vs count all currently AI-commanded formations.
8. **Q8 — `EditedContent` authored-reserve / policy changes**: preserve persisted `effective_reserve` cohort of active battles [Recommended] vs refuse incompatible edits explicitly.
9. **Q9 — Rearward repositioning scope**: once per formation per battle [Recommended] vs rearm once per genuine operational plan switch.
