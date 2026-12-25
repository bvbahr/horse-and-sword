# Design — Army Commander Slice 2 (`slice/s-army-commander-2`)

Extends Layer 4 (`core/battle/ai_assess.pmr`, `core/battle/ai_plan.pmr`) and Layer 3 (`core/battle/ai.pmr`) atop `D-W7372W4XQZPDEO6G` (PlanIntent boundary), `D-R2I3PI5SLS7CJUJK` (Fluid Formations `MarchMode.Lateral` + `has_target_facing` + `columns` reshaping), and `D-PQKRP7TP742ZRI5A` (Layer 1 soldier brains), with **zero wire changes**, **zero changes to `sim.pmr`/`company.pmr`/`orders.pmr`**, and **zero per-tick heap allocations**.

---

## 1. Frozen Initial Dynamic Reserve Cohort

### Problem & Invariants
In Slice 1, reserves come exclusively from scenario JSON (`group.reserve == true`). An army authored without reserve groups has zero operational reserve even under defensive or methodical personas (`cautious_castellan`, `calculating_marshal`). Conversely, re-designating reserves mid-battle breaks `line_start` attrition accounting (`commit_loss`) and irreversible `committed` semantics.

Slice 2 introduces a **one-shot frozen dynamic reserve cohort** selected deterministically on a side's **first operational activation** (`not side_plan.active`, i.e. tick 0) and persisted verbatim in Save v21 thereafter:

1. **Separated authored vs dynamic storage**:
   - `Commander.authored_reserve: Array[bool]` — immutable from `scenario.groups[i].reserve`.
   - `Commander.dynamic_reserve: Array[bool]` — persisted per formation in Save v21; initially all `false`; mutated **at most once** per side during `freeze_dynamic_reserves(...)` right before initial `SideAssessment.build` on the tick `side_plan.active` flips `false -> true`.
   - Helper `is_reserve(commander, form_idx) -> bool` returns `authored_reserve[form_idx] or dynamic_reserve[form_idx]`.
   - Structural invariant (enforced fail-closed in `ai::get`): `authored_reserve[i]` and `dynamic_reserve[i]` are mutually exclusive (`not (authored_reserve[i] and dynamic_reserve[i])`).
2. **Immutable casualty baseline (`line_start`)**:
   - `line_start[side]` is always the exact sum of `w.formations[i].member_count` (`group.count`) over formations on `side` with `not is_reserve(commander, i)`.
   - Recomputed once immediately after `freeze_dynamic_reserves(side)` and reconstructed identically in `ai::get` right after loading `dynamic_reserve` — no redundant persisted integer can drift out of sync.
   - `roles[i]` for own-side formations (`form.side == side_idx`) is updated via `role_for(capabilities[i], is_reserve(commander, i))` at the same instant (and reconstructed in `ai::get`).
3. **Zero opponent leakage (side-processing-order invariance)**:
   - Side 0 and Side 1 execute sequentially in `decide()`. A side's private dynamic reserve choice MUST NEVER influence how the opposing side evaluates it!
   - `SideAssessment.build` already reads `reserves` strictly inside `if form.side == side_idx` (enemy counts use only immutable `capabilities` and `affinities`).
   - In `core/battle/ai.pmr` Step D5 (`enemy_indices`), replace `commander.roles[form_idx] == Role.Line` on `form.side != side_idx` with public physical/scenario truth: `commander.capabilities[form_idx] == ai_assess::Capability.Line and not commander.authored_reserve[form_idx]`.
   - Audit confirms every other read of `commander.roles` and `is_reserve` in `ai.pmr` is strictly scoped to `form.side == side_idx`.
4. **Policy gate, co-op seat protection, and front-line safety floor**:
   - Runs ONLY when `not side_plan.active`, `persona.adaptive`, `persona.dynamic_reserve_share > 0.0`, and `authored_reserve_count(side) == 0` (owner decision call Q1 confirms reserve-less-only vs top-up; fixed-policy personas enforce `dynamic_reserve_share == 0.0` fail-closed in `content.pmr`, preserving `coop`, `tactical_flank`, `strike_apart`, `bench/trials` 100%).
   - Eligible candidate formations on `side`:
     - `is_commandable(commander, w, i)` (`commander == AI_COMMANDER and snap_ai_alive > 0`),
     - `w.formations[i].seat < 0` (never confiscates a player-seat formation waiting for co-op join),
     - `not authored_reserve[i]`,
     - `not form_in_contact(commander, w, i)` and not within `exec.self_defense_m`.
   - **Front-line safety floor**:
     - Primary pool: eligible `Capability.Line` formations. Never freeze a `Line` candidate if doing so would leave fewer than `2` live coherent non-reserve `Capability.Line` formations on `side` (so a 1- or 2-block line never strips its front).
     - Secondary fallback (all-cavalry armies with zero `Line` formations): eligible `Capability.Mobile` formations, keeping at least `2` live coherent non-reserve `Capability.Mobile` formations so envelopment wings stay viable.
   - **Deterministic geometry-first candidate ranking**:
     - Compute `front_most_along` across live coherent non-reserve `Line` formations on `side` (or `Mobile` in all-cavalry fallback), plus lateral extremes `leftmost_idx` and `rightmost_idx` among `Line` formations.
     - **Tier 0 (rear-deployed)**: candidates already positioned behind the front by at least `exec.reinforce_gap_m` (`anchor_along <= front_most_along - exec.reinforce_gap_m`), ordered by furthest rear (`anchor_along` ascending), then most central (`abs(anchor_across - across_mid)` ascending), then lowest formation index.
     - **Tier 1 (interior co-planar)**: when no Tier 0 candidate remains, exclude `leftmost_idx` and `rightmost_idx` (never stripping outer flank anchors!) and rank interior candidates by: closest to lateral center (`abs(anchor_across - across_mid)` ascending), then affinity preference (`Neutral`/`Shock` preferred over `Anvil` flank/line pins), then closest power to remaining `target_power`, then lowest formation index.
   - **Selection stopping rule**:
     - `target_power = commandable_power * persona.dynamic_reserve_share`.
     - `hard_cap_power = commandable_power * min(persona.dynamic_reserve_share * 1.5, exec.dynamic_reserve_max_share)` (default `dynamic_reserve_max_share = 0.35`).
     - Select greedily up to `exec.dynamic_reserve_max_count` (default `2`) while `selected_power < target_power`, rejecting any candidate that would push `selected_power + cand_power > hard_cap_power` (preventing one huge 50%-power formation from becoming a reserve).
5. **Safe Opening Step-Back via Fluid Formations (`MarchMode.Lateral`)**:
   - If a frozen dynamic reserve starts flush in a co-planar front line (`mean_line_along - anchor_along < exec.dynamic_reserve_stepback_m * 0.5`) while the army is **not advancing** (`not intent.advancing`, e.g. `Opening` or `DefensiveCounter`), holding in place on the front rank exposes it immediately to melee.
   - When `not in_contact`, `body_nearest_clear > intent.hold_engage_m + step_m`, `not form.ordered` (or continuing its step-back stage), and a single bounded rearward shift `step_m = min(exec.dynamic_reserve_stepback_m, lat_limit_of(w, form_idx))` fits on field (`footprint_fits_on_field`) and clears all friendly bodies (`flank_segment_clear`):
     - `ReserveHold` emits `orders::Aim.March(x = pt.x, y = pt.y, columns = 0, has_facing = true, facing = axis_heading)` with `hold_on_arrive = true`.
     - Because `dist <= lat_limit` and `facing_diff <= lateral_max_turn_rad`, `orders::decide_march_mode` latches **`MarchMode.Lateral`**: the formation steps cleanly ~16–20 m behind the line without wheeling 180°, then settles in `Hold` facing the enemy.
   - When `intent.advancing == true`, the front line marches ahead of the stationary `ReserveHold` naturally — no backward step is issued.

---

## 2. Extended Operational Plan Families (`PlanKind`)

Append two new operational plans in fixed deterministic tie-break order:
```text
PlanKind { Envelopment = 0, DefensiveCounter = 1, DirectAssault = 2, RefusedFlank = 3, CenterBreakthrough = 4 }
```
Appending preserves exact numeric stability of Slice 1 enum values and tie-break precedence among the original 3 plans.

### 2.1 `PlanKind.RefusedFlank` (Oblique Attack + Safe Lateral Echelon)

**Concept:** Concentrate offensive weight on the stronger / better-positioned wing (main effort) while deliberately delaying engagement on the weaker wing (refused wing) via a one-time bounded `MarchMode.Lateral` oblique echelon and disciplined `Task.RefusedHold` — without ever kiting endlessly or withdrawing a formation already in melee.

1. **Assessment (`SideAssessment`)**:
   - Compute lateral midpoint `across_mid` over live coherent friendly non-reserve formations (fallback `0.0`).
   - Partition live coherent friendly non-reserve power and live enemy power into Left (`across < across_mid`, tie-break lower index) and Right (`across >= across_mid`).
   - Compute dimensionless wing power margins in `[-1.0, +1.0]`:
     - `left_margin = (friendly_left_share - enemy_left_share) + (if feasible_left and not feasible_right then weights.single_corridor_wing_bonus else 0.0)`
     - `right_margin = (friendly_right_share - enemy_right_share) + (if feasible_right and not feasible_left then weights.single_corridor_wing_bonus else 0.0)`
     - `wing_asymmetry = abs(left_margin - right_margin) * 0.5` (in `[0.0, 1.0]`).
     - `preferred_main_wing`: `-1` if `left_margin > right_margin + 0.02`, `+1` if `right_margin > left_margin + 0.02`, else `0` (symmetric tie — broken deterministically by `-1` or seeded wing draw when `opening_variety_margin > 0.0`).
   - Also expose `commandable_front_lines: int` (live AI-commandable non-reserve `Capability.Line` formations on `side_idx`).
2. **Feasibility & Wing Selection**:
   - Hard feasible iff `commandable_front_lines >= 2`.
   - `SidePlan.wing_mode` stores the **main-effort (attacking) wing**: `WingMode.Left` or `WingMode.Right` (NEVER `None` or `Both` for `RefusedFlank`, enforced fail-closed in `ai::get`).
   - The **refused wing** is `-main_wing`.
   - On review while already executing `RefusedFlank`, retain the current `wing_mode` unless the opposite wing dominates by `>= weights.refused_wing_flip_margin` (hysteresis preventing wing flip-flop mid-battle!).
3. **Scoring**:
   - `refused_score = assess.wing_asymmetry * weights.wing_asymmetry_weight + mild_deficit * weights.outnumbered_refused_weight + single_corridor_bonus + persona.bias_refused_flank`
   - Where `mild_deficit = clamp(1.0 - assess.strength_ratio, 0.0, 0.35)` (oblique attack shines when slightly outnumbered or facing asymmetric frontage; deeply outnumbered anvil armies still prefer `DefensiveCounter`).
4. **`PlanIntent` & Operational `Assignment.RefusedWing`**:
   - Append `Assignment.RefusedWing` after `Assignment.Reserve`.
   - `PlanIntent` carries:
     - `refused_wing: int` (`-1` or `+1` when `plan == RefusedFlank` and `phase != BattlePhase.Release`; `0` otherwise).
     - `refused_echelon_m: f32` (from `PlanSpec`, e.g., `18.0 m`).
     - `allow_flank_left` / `allow_flank_right`: in `RefusedFlank`, `flank_enable` authorizes offensive flanking **only on the main-effort wing** (`wing_mode`), while mobile units on the refused wing stay eligible for `ScreenFlank`!
   - **Operational assignment rule** (before Phase D):
     - When `intent.refused_wing != 0`, sort live AI-commandable non-reserve `Capability.Line` formations along `intent.refused_wing` (outermost on the refused wing first).
     - Assign the outermost `refused_count = clamp(int(floor(f32(n) * plan_spec.refused_wing_share)), 1, n - 1)` formations (e.g., `refused_wing_share = 0.45`: 1 of 2, 1 of 3, 1 of 4, 2 of 5, 2 of 6 — always keeping strictly more or equal main-effort line blocks, and `>= 1` on both!) to `Assignment.RefusedWing`!
     - Wait: if a formation in that outer refused slot is ALREADY in physical melee (`form_in_contact`), it still keeps `Assignment.RefusedWing` operationally while Phase B1/D5 runs `Task.EngageSector` so it fights cleanly without withdrawing — and once `BattlePhase.Release` fires, `intent.refused_wing` becomes `0`, promoting all `RefusedWing` formations to `Assignment.FrontLine` to sweep forward!
   - **Corridor assessment parity**:
     - Because `RefusedFlank` authorizes flanking only on the main-effort wing (and only `Envelopment` requires corridor feasibility to be feasible), `Envelopment` corridor projection in `decide_side` remains completely unaffected and 1:1 with pre-D4 retention!
     - Add `Task.RefusedHold` to the `Task` enum (appended after `FlankStrike`) and handle it in `evaluate_transit_b3` (transit stall check when `has_stage`!), Phase B1 self-defense (non-combat -> immediately converts to `EngageSector` on contact or within `self_defense_m`), Phase B2 invalidation (invalidates when `assignment != Assignment.RefusedWing` or `intent.refused_wing == 0`!), and corridor assessment (`None, HoldLine, ReserveHold, RefusedHold` fresh check if mobile, though `RefusedWing` is strictly `Capability.Line`).
5. **Layer 3 Execution (`Task.RefusedHold` — Zero Kiting, Zero Contact Withdrawal)**:
   - In Step D5, `Assignment.RefusedWing` formations are:
     - **Excluded** from `line_is_adv` (never advancing with the main wing, never slowing `sync_base_along`),
     - **Included** in `line_indices` as fixed physical lateral neighbours (advancing main-effort blocks never laterally overlap them!).
   - Compute `main_front_along` = weighted mean `anchor_along` of live coherent `FrontLine` (`not RefusedWing`, `not is_reserve`) `Capability.Line` formations on `side_idx`.
   - For each unassigned `Assignment.RefusedWing` formation:
     - If `form_in_contact` or `body_nearest_clear <= intent.hold_engage_m` -> `Task.EngageSector` (never retreats from melee or close threat!).
     - Else compute target echelon depth `want_along = main_front_along - intent.refused_echelon_m`.
     - **Anti-kiting invariant**: only issue a `MarchMode.Lateral` step-back if:
       1. `anchor_along > want_along + exec.arrive_tol_m` (not yet echeloned behind the main effort!),
       2. `body_nearest_clear > intent.hold_engage_m + step_m` (strictly clear of approaching enemy!),
       3. `not commander.stalled_this_tick[form_idx]`,
       4. Step distance `step_m = min(anchor_along - want_along, min(intent.refused_echelon_m, lat_limit_of(w, form_idx)))` is `> exec.arrive_tol_m`,
       5. Destination `pt = frame_to_world(&frame, anchor_along - step_m, anchor_across)` satisfies `footprint_fits_on_field` AND clears all other live friendly formations (`flank_segment_clear`).
     - When all 5 hold: set `Task.RefusedHold` with `has_stage = true`, emit `orders::Aim.March(x = pt.x, y = pt.y, columns = hold_cols, has_facing = true, facing = axis_heading)` with `hold_on_arrive = true`.
     - Otherwise: set `Task.RefusedHold` with `has_stage = false`, emit `orders::Aim.Hold(columns = hold_cols)` (width-matching against opposing non-mobile formation within `line_neighbor_half_w`).
   - Because `main_front_along` advances forward as soon as `Clash` begins (`advance_in_clash = true`), `anchor_along <= main_front_along - refused_echelon_m` becomes satisfied permanently after the initial oblique step — guaranteeing **at most one bounded echelon step, zero backwards kiting, and forward-facing formation discipline throughout**.

### 2.2 `PlanKind.CenterBreakthrough` (Deepened Central Spearhead + Controlled Second-Echelon Exploitation)

**Concept:** Keep Step D5's order-preserving non-overlapping lanes intact (preventing the blind-convergence congestion Astra warned about!), deepen the chosen central spearhead formation via Fluid Formations `columns` reshaping, stack a trailing second-echelon reserve directly behind the spearhead's rear OBB, and release that echelon into the center once the spearhead makes contact against a weakened/broken center or opens a gap.

1. **Assessment (`SideAssessment`)**:
   - `commandable_reserves: int` — live AI-commandable `is_reserve` formations (uncommitted OR committed, so committing the echelon reserve mid-breakthrough never triggers spurious hard infeasibility!).
   - `center_power_ratio: f32` — ratio of central friendly power (central `Line` spearhead candidate + commandable reserve power) to opposing central `Line` power (fallback `strength_ratio` if enemy has no center line).
   - `best_spearhead: int` — deterministic central live AI-commandable non-reserve `Capability.Line` formation index (`-1` if none), chosen by:
     - Minimizing normalized lateral distance `abs(anchor_across - across_mid) / max(line_span_m, 1.0)` minus a bounded shock/power preference `(if affinity == Shock then 0.25 else 0.0) + 0.1 * clamp(snap_power / max(mean_line_power, 1.0) - 1.0, -0.5, 0.5)`, tie-broken by lowest formation index.
2. **Feasibility & Spearhead Stability (`SidePlan.focus_form`)**:
   - Hard feasible iff `commandable_front_lines >= 1` AND `commandable_reserves >= 1` (there MUST be both a live central front spearhead and a second-echelon reserve — authored or frozen dynamic — to execute an echelon breakthrough; otherwise degrades cleanly to `DirectAssault` / `DefensiveCounter`!).
   - `SidePlan.focus_form: int`:
     - `-1` for all non-`CenterBreakthrough` plans (validated fail-closed in `ai::get`).
     - For `CenterBreakthrough`: set to `assess.best_spearhead` on activation/plan switch; **retained** across ticks as long as `focus_form` remains live, `is_commandable`, `not is_reserve`, and `capabilities[focus_form] == Capability.Line` (zero flicker between two symmetric center blocks!); re-elected to `assess.best_spearhead` on the next decision tick if `focus_form` dies or leaves AI command!
   - `SidePlan.wing_mode` is canonically `WingMode.None` for `CenterBreakthrough`.
3. **Scoring**:
   - `breakthrough_score = assess.friendly_shock_share * weights.center_shock_weight + max(assess.center_power_ratio - 1.0, 0.0) * weights.center_power_weight + (if wing == WingMode.None then weights.narrow_field_breakthrough else 0.0) + weights.echelon_reserve_bonus + persona.bias_center_breakthrough`.
4. **`PlanIntent` & Layer 3 Execution (Zero Congestion)**:
   - `PlanIntent` adds:
     - `spearhead_form: int` (`side_plan.focus_form` when `plan == CenterBreakthrough`, else `-1`),
     - `breakthrough_column_share: f32` (from `PlanSpec`, e.g., `0.75` for `CenterBreakthrough`, `0.0` for others),
     - `breakthrough_exploit_alive: f32` (from `PlanSpec`, e.g., `0.70` — opposing center alive fraction below which the second echelon commits to press/exploit!).
   - **Spearhead deepening in Step D5**:
     - All advancing `FrontLine` blocks retain Step D5's monotonic rank pairing and non-overlapping lateral lanes!
     - For `spearhead_form` (when unengaged and `breakthrough_column_share > 0.0`), instead of widening to match enemy width, request narrowed/deepened columns `world::clamp_columns(w, spearhead_form, max(1, int(round(f32(base_cols) * intent.breakthrough_column_share))))`, updating `prosp_half_w[spearhead_form]` before lateral lane spacing so neighbours naturally close slightly toward its shoulders without overlapping!
   - **Second-Echelon Shadowing (`ReserveHold`)**:
     - When `intent.spearhead_form >= 0` and an uncommitted reserve executes `ReserveHold`, choose the closest eligible uncommitted reserve (preferring `Capability.Line` / `Shock` infantry, fallback `Mobile`) as the primary breakthrough echelon and anchor its shadow point directly behind **`spearhead_form`'s rear OBB**:
       - `along = commander.along_lo[spearhead_form] - intent.reserve_trail_m` (e.g., `18–22 m` behind the spearhead's rear rank, strictly outside collision range!),
       - `across = commander.anchor_across[spearhead_form]`,
       - `has_facing = true, facing = axis_heading`, `hold_on_arrive = true`!
     - Because `along_lo[spearhead] - reserve_trail_m` stays cleanly behind the spearhead's moving rear rank, the echelon follows closely in column WITHOUT rear-ending the spearhead!
   - **Controlled Exploitation Commitment (Step D2b — right after crisis reinforcement D2)**:
     - Normal distress reinforcement (Step D2) and flank screening (Step D1) still take priority if any ally is in crisis or threatened on a wing.
     - Otherwise, when `intent.spearhead_form >= 0` and the spearhead is live and **in physical contact** (`form_in_contact(spearhead)`) OR `BattlePhase.Release`:
       - Identify the spearhead's opposing center enemy `center_foe = contact_target_for(..., spearhead)`.
       - Check breakthrough trigger:
         1. **Center weakened / contested**: `center_foe >= 0` and `f32(snap_alive[center_foe]) / f32(max(w.formations[center_foe].member_count, 1)) <= intent.breakthrough_exploit_alive` (or `spearhead` has been in contact with `center_foe` and `local_ratio[spearhead] <= 1.25`), OR
         2. **Gap opened**: no live opposing `Line` enemy stands directly in front of `spearhead` within `intent.engage_m` (`center_foe < 0` or `body_clear_between(spearhead, center_foe) > intent.engage_m`).
       - When triggered, commit the closest uncommitted reserve within `intent.support_max_dist_m`:
         - If a **gap opened** (or `center_foe` is broken/dead), assign `Task.EngageSector` targeting the best exposed enemy behind/adjacent to the gap (preferring enemies behind the front line or inner flank of adjacent enemy line!) so the echelon pours cleanly through the breach!
         - If `center_foe` is **weakened & engaged by the spearhead**, assign `Task.ReserveReinforce` supporting `spearhead_form` against `center_foe` (using `compute_reinforce_order` so it stages cleanly behind `spearhead`'s rear OBB and engages without blind lane-crossing!).
         - Note on `reserve_reinforce_retained`: while `intent.spearhead_form == cur_ally` and `form_in_contact(cur_ally)`, keep the breakthrough reinforcement retained even if `cur_ally`'s distress is 0 (so the echelon doesn't immediately drop its breakthrough push on the very next tick!). Share this exact predicate in `reserve_reinforce_retained` so Layer 4 corridor assessment agrees 1:1!

---

## 3. Optional Deterministic Seeded Opening Variety

### Design (Per Astra Slice 1 Architectural Guidance)
- **One-shot at initial activation (`not was_active`)**: NEVER resampled on subsequent periodic reviews, soft pivots, or hard infeasibility degradations!
- **Pure integer domain-separated PRNG (zero float-libm portability risk)**:
  - `Commander` stores `scenario_seed: u64` from `battle.scenario.seed`.
  - SplitMix64 helper in `core/battle/ai_plan.pmr`:
    - `fn mix64(seed: u64) -> u64` (standard 64-bit SplitMix64 bit-avalanche using `wrapping_add` / `wrapping_mul` / shifts / XOR — 100% identical across all platforms and compilers!).
    - Domain tags:
      - `OPENING_PLAN_DOMAIN: u64 = 0x504c414e5f4f504e` (`"PLAN_OPN"`)
      - `OPENING_WING_DOMAIN: u64 = 0x57494e475f4f504e` (`"WING_OPN"`)
- **Selection algorithm (`choose_opening_plan`)**:
  - If `not persona.adaptive` or `persona.opening_variety_margin <= 0.0`: return exact `best_feasible_plan(scores)` (pure argmax, fixed `PlanKind` enum tie-break).
  - Otherwise:
    1. Compute `best_score = max(scores.score[slot])` across all feasible `slot in 0..#enum_count(PlanKind)`.
    2. Collect every feasible `slot` with `scores.score[slot] >= best_score - persona.opening_variety_margin` in fixed enum order into a fixed stack array `[#enum_count(PlanKind)]int` (zero allocation!).
    3. If `cand_count <= 1`: return `PlanKind(cands[0])`.
    4. Else draw `h = mix64(scenario_seed ^ OPENING_PLAN_DOMAIN ^ wrapping_mul(u64(side_idx) + u64(1), 0x9e3779b97f4a7c15))` and return `PlanKind(cands[int(h % u64(cand_count))])`.
- **Symmetric wing tie-break**:
  - When `not was_active`, `persona.adaptive`, `persona.opening_variety_margin > 0.0`, and a chosen plan needs a single wing with exact geometric symmetry (`Envelopment` with `feasible_left and feasible_right and not feasible_both` when no spatial side preference exists, OR `RefusedFlank` when `preferred_main_wing == 0`):
    - Draw `w = mix64(scenario_seed ^ OPENING_WING_DOMAIN ^ wrapping_mul(u64(side_idx) + u64(1), 0x9e3779b97f4a7c15))` -> `(w & u64(1)) == u64(0)` chooses `WingMode.Left`, else `WingMode.Right`.
- **Save-resume & determinism**:
  - Once selected on tick 0, the chosen `SidePlan.plan` and `SidePlan.wing_mode` are persisted in Save v21. Subsequent ticks and restored sessions NEVER re-invoke `choose_opening_plan`.
  - Fixed-policy personas (`stand`, `assail`, `envelop`) require `opening_variety_margin == 0.0` fail-closed at load time.

---

## 4. Content Schema (`content/battle/ai.json`), Save v21 & Performance

### 4.1 `content/battle/ai.json` Changes (Fail-Closed Validated)
- `execution` adds:
  - `dynamic_reserve_max_share: f32` (`0.35`, range `[0.0, 0.5]`)
  - `dynamic_reserve_max_count: int` (`2`, range `[0, 8]`)
  - `dynamic_reserve_stepback_m: f32` (`18.0`, range `[0.0, 50.0]`)
- `assessment` adds:
  - `wing_asymmetry_weight: f32` (`1.2`, range `[0.0, 10.0]`)
  - `outnumbered_refused_weight: f32` (`1.1`, range `[0.0, 10.0]`)
  - `single_corridor_wing_bonus: f32` (`0.2`, range `[0.0, 2.0]`)
  - `refused_wing_flip_margin: f32` (`0.25`, range `[0.0, 2.0]`)
  - `center_shock_weight: f32` (`1.0`, range `[0.0, 10.0]`)
  - `center_power_weight: f32` (`0.9`, range `[0.0, 10.0]`)
  - `narrow_field_breakthrough: f32` (`0.3`, range `[0.0, 5.0]`)
  - `echelon_reserve_bonus: f32` (`0.25`, range `[0.0, 5.0]`)
- `plans` grows from 3 to 5 typed entries (`envelopment`, `defensive_counter`, `direct_assault`, `refused_flank`, `center_breakthrough`), each carrying:
  - Existing fields, plus:
  - `refused_wing_share: f32` (`0.0` on non-refused plans, `0.45` on `refused_flank`; range `[0.0, 0.5]`, validated `> 0.0` iff `kind == RefusedFlank`),
  - `refused_echelon_m: f32` (`0.0` on non-refused plans, `18.0` on `refused_flank`; range `[0.0, 60.0]`, validated `> 0.0` iff `kind == RefusedFlank`),
  - `breakthrough_column_share: f32` (`0.0` on non-breakthrough plans, `0.75` on `center_breakthrough`; range `[0.0, 1.0]`, validated in `(0.0, 1.0]` iff `kind == CenterBreakthrough`),
  - `breakthrough_exploit_alive: f32` (`0.0` on non-breakthrough plans, `0.70` on `center_breakthrough`; range `[0.0, 1.0]`, validated in `(0.0, 1.0]` iff `kind == CenterBreakthrough`).
- `personas` adds:
  - `bias_refused_flank: f32` (`[-5.0, 5.0]`)
  - `bias_center_breakthrough: f32` (`[-5.0, 5.0]`)
  - `dynamic_reserve_share: f32` (`[0.0, 0.5]`; fail-closed `== 0.0` when `not adaptive` or `> execution.dynamic_reserve_max_share`)
  - `opening_variety_margin: f32` (`[0.0, 5.0]`; fail-closed `== 0.0` when `not adaptive`)

### 4.2 Save v21 (`core/save/header.pmr` `VERSION = 20 -> 21`)
- `ai::put` / `ai::get` / `ai::digest` add:
  - Per side: `side_plan.focus_form: i32` (`-1` or valid formation index on `side_idx`).
  - Per formation: `dynamic_reserve: flag`.
- Fail-closed invariants enforced in `ai::get`:
  - **Both `SameContent` and `EditedContent`**:
    - `not active => is_canonical_inactive` (including `focus_form == -1`) and every formation on `side` has `dynamic_reserve == false`.
    - `plan == Envelopment => wing_mode in {None, Left, Right, Both}` and `focus_form == -1`.
    - `plan == RefusedFlank => wing_mode in {Left, Right}` and `focus_form == -1`.
    - `plan == CenterBreakthrough => wing_mode == None` and `focus_form` is either `-1` (only if no eligible spearhead survived on load under `EditedContent`, or valid live non-reserve `Capability.Line` on `side` under `SameContent`). Wait: what if `focus_form` died between two decision ticks before the save was written?!
      - **CRITICAL SAVE-AT-ANY-TICK CATCH!** A host save can be written at ANY tick (e.g., tick 635, between 1 Hz AI decision ticks 600 and 660)! The spearhead formation (`focus_form`) COULD have had its last soldier die at tick 620, or been taken over by a player seat at tick 625 (`on_seat_handoff`)!
      - Therefore, `SameContent` validation on `focus_form` checks **structural validity** (`focus_form == -1` if cleared on seat handoff, OR `0 <= focus_form < form_count` and `w.formations[focus_form].side == side_idx` and `capabilities[focus_form] == Capability.Line` and `not is_reserve(focus_form)`) — NEVER rejecting a save just because the spearhead died between decision ticks! And `on_seat_handoff` clears `side_plan.focus_form = -1` (setting `review_pending = true`) if a player takes over `focus_form`!
    - `plan in {DefensiveCounter, DirectAssault} => wing_mode == None` and `focus_form == -1`.
    - `dynamic_reserve[i] and authored_reserve[i]` -> corrupt in `SameContent`; reconciled (`dynamic_reserve = false`) in `EditedContent`.
    - `Assignment.RefusedWing`: requires `not is_res` and `capabilities[i] == Capability.Line` and `plan == RefusedFlank` and `phase != Release` (fail-closed in `SameContent`; reconciled in `EditedContent`).
    - `Task.RefusedHold`: requires `Assignment.RefusedWing` and `target_enemy == -1`, `support_ally == -1`, `wing == 0` (optional `has_stage` like `ReserveHold`).
  - **Under `SameContent` only**:
    - `dynamic_reserve[i] == true` rejected if `persona == none`, `not persona.adaptive`, `persona.dynamic_reserve_share <= 0.0`, or (under reserve-less-only policy) `authored_reserve_count(side) > 0`.
  - **Under `EditedContent`**:
    - Frozen `dynamic_reserve` stays intact on active AI sides (never mutating casualty cohorts mid-battle!), clearing only if `authored_reserve` became `true` or `persona` was removed; `line_start` and `roles` are rebuilt identically from `is_reserve`, and `Assignment` / `Task` / `focus_form` are reconciled against resolved `PlanIntent` using the exact same rules as `decide_side`!

### 4.3 Performance & Zero-Allocation Guarantee
- All new scratch buffers (`refused_slots`, `cand_indices`, etc.) are preallocated once in `Commander.make` (or fixed stack arrays of size `#enum_count(PlanKind) == 5`).
- Zero heap allocations during `decide()`, `SideAssessment.build`, `PlanScores.evaluate`, or `freeze_dynamic_reserves`.
- O(F) cost for wing assessment, spearhead election, and frozen reserve selection (negligible at 128 formations / 5,120 agents, keeping 128-formation `command (review)` well under 1.0 ms on `deb15.lan`).

---

## 5. Owner Design Decisions to Confirm Before `execute`

1. **Dynamic reserve policy on authored-reserve scenarios**: reserve-less armies only (recommended) vs top-up toward `dynamic_reserve_share`.
2. **Dynamic reserve opening step-back**: bounded `MarchMode.Lateral` step-back when flush in a non-advancing line (recommended) vs hold in place.
3. **`RefusedFlank` repositioning**: one-shot bounded `MarchMode.Lateral` oblique step-back + hold (recommended) vs delay-only at spawn.
4. **Shipped `opening_variety_margin` default**: subtle default on adaptive personas (`0.12–0.15`, `0.0` on fixed personas, recommended) vs `0.0` everywhere by default.
5. **`audacious_warlord` dynamic reserve share**: small punchy echelon reserve (`0.15`, enabling `CenterBreakthrough` on reserve-less heavy armies) vs `0.0` (pure all-in front wave on reserve-less armies).
