# Design — Fluid Formations & Heading-Oscillation Fix (`U-5PA6LHS64TD3CQEX`)

> Terminology note: All new types, fields, schema keys, comments, tests, and docs use **`Formation`** rather than `company`. Legacy file/table names (`core/battle/company.pmr`, `content/battle/companies.json`) remain in place during this slice to avoid merge conflicts with sibling branches; the standalone mechanical rename stays tracked in `B-ANLBFXKR73JX2DYI`.

---

## Problem

Five related rigidity and oscillation defects affect Formations in battle today (`B-O67ENFMRSE4R4ODY` + `B-LYGJ6CQ735NQJDZE`):

1. **Dual-threat heading oscillation (`B-LYGJ6CQ735NQJDZE`) — empirically reproduced**:
   - Running `army_personas` and `coop` reproduces the exact ~±20–23° pendulum oscillation reported by the owner:
     - In `army_personas`, `east-spear-south` (`f=9`, `Task.EngageSector`) bounces between `west-sword-south` (`+175.7°`) and `west-spear-south` (`-138.6°`) every exact `5.0 s` (`task_persist_s`, `45.7°` peak-to-peak swing) even though `west-spear-south` is `4–8 m` closer by body centroid the entire time.
     - In `coop`, `west-5` (`f=4`) and `east-5` (`f=14`) oscillate `±18–23°` (`30–46°` peak-to-peak) every `4–6 s`; `east-5` abandons `west-5` standing `29.2 m` straight ahead in favor of diagonal neighbors `40.5 m` away, and `west-5` also flips under `Posture.Hold` (`wheel_on_hold`).
   - **Mathematical root cause (3 interlocking defects)**:
     1. **Rotating-OBB positive feedback**: Both Layer 2 (`company.pmr` `NearestEnemy.for_formation` & `focus_enemy` switching) and Layer 3 (`ai.pmr` `body_nearest_enemy` & `engage_sector_retarget_target`) compare candidate enemies using `geometry::frontage_clearance(mine_box, enemy_box)`. Because both boxes are wide oriented rectangles (`±12 m` to `±25 m`), wheeling either formation by `theta` shifts `frontage_clearance` by up to `width * sin(theta)` (`~8–17 m`) with zero centroid motion — exceeding both Layer 3 `waypoint_reissue_m` (`5.0 m`) and Layer 2 `focus_switch_margin_m` (`6.0 m`). Turning toward A literally makes A look farther and B look closer.
     2. **Zero-hysteresis `urgent_flank` boundary (`ai.pmr:1051`)**: `target_far = cur_dist > self_defense_m` lets `near_dist <= self_defense_m` flip targets on a `0.01 m` margin without waiting for `task_persist_ticks`.
     3. **Full translation stall during medium turns**: `wheel_slow_angle_deg = 25°` drops translation speed to `0.0` AND wheel tip speed consumes the entire `slot_budget`, so an oscillating formation pivots in place and never closes distance on its committed target before `task_persist_s` elapses.

2. **Immutable formation dimensions (`B-O67ENFMRSE4R4ODY` #1)**:
   - `world::Formation` binds an immutable `shape` (`w.shapes[form.shape].columns`). Neither player `March` orders nor AI orders can widen a line, deepen a block, narrow a cavalry wing through a corridor, or specify desired final facing.
   - `core/battle/ai.pmr` caches `foot_half_w` and `foot_depth` once at `Commander.make` from spawn dimensions rather than tracking live and prospective formation dimensions.

3. **Rigid wheel-and-march on short lateral shifts (`B-O67ENFMRSE4R4ODY` #2)**:
   - `company.pmr` always aims `heading` at `(goal_x, goal_y)` during `Posture.March` and zeroes forward translation whenever `abs(wanted) >= wheel_slow_angle_rad`. Moving a 25-column formation `10 m` sideways forces a full 90° formation wheel, halting translation while outer files swing `19 m` around an arc, and leaving the formation facing sideways at arrival.
   - `sim.pmr` pins foot soldiers' `face_x/y` to `formation.dir` when `hold_facing` is true rather than letting soldiers turn in place to march sideways and face front again on arrival.

4. **Within-file-only casualty compaction (`B-O67ENFMRSE4R4ODY` #3)**:
   - `company.pmr::close_ranks` only compacts within each fixed column `slot % columns`. Flank losses leave completely empty files and a hollow, lopsided footprint; uniform losses leave a paper-thin 1-rank ribbon across the original width.

5. **Idle soldiers on partial/corner melee contact (`B-O67ENFMRSE4R4ODY` #4)**:
   - At `front_share >= 0.15` (measured against eligible front soldiers), `Posture.Engaged` zeroes formation anchor speed and locks heading (`in_clash` locks at `front_share > 0.05`).
   - Idle front-wing soldiers search only `min(acquire_range, leash_m + reach) = 3.9 m` around their static frozen slot; rear ranks (`rank >= active_ranks`) are restricted to `reach + 0.6 m` self-defense; flank/corner contacts outside the 120° forward cone do not trigger engagement or wrapping at all. Most of the formation stands still while a corner fights.

---

## Approach (Revised per Astra 6.3 Design Review)

All five fixes share one clean Layer 2 -> Layer 1 architecture, keeping serial formation decisions in `sim::march`, immutable directives and parallel soldier steering in `sim::steer`, data-driven tuning in `content/battle/companies.json` & `content/battle/ai.json`, and 100% deterministic `1t == 4t` / Save v18 / Wire v18 compatibility.

### 1. Heading-Independent Threat Comparison & Hysteresis (`B-LYGJ6CQ735NQJDZE`)
- **Separate physical-contact clearance from threat-ranking distance**:
  - Retain exact symmetric OBB-to-OBB `geometry::frontage_clearance(mine, enemy)` and Layer 3 `body_nearest_enemy` / `body_nearest_clear` strictly for **physical proximity & corridor clearance gates** (`<= contact_clear_m`, `disengage_clear_m`, `self_defense_m`, `screen_trigger_m`, `support_radius_m`, `wheel_threat_enter_m` / `wheel_threat_exit_m`, distress, `ai_assess.pmr`).
  - Add pure helper `geometry::threat_distance(mine, enemy)`:
    - Heading-independent **centroid distance with bounded orientation-independent size adjustment**:
      `max(0.0, hypot(enemy.body_x - mine.body_x, enemy.body_y - mine.body_y) - sqrt(enemy.half_w * enemy.half_d))`.
    - Invariant to BOTH `mine`'s box rotation AND `enemy`'s box rotation (eliminating `width * sin(theta)` positive feedback completely even when two wide lines wheel simultaneously).
    - When deciding whether to abandon an already committed non-contacting target, require corroborating advantage from `mine`'s rotation-invariant front-rank anchor `(form.x, form.y)` when `mine` is deep (`mine.half_d > 3.0`), preventing deep-column anchor-pivot centroid swings from causing flips.
- **Layer 2 (`company.pmr`)**:
  - Physical contact (`frontage_clearance <= contact_clear_m`) always takes priority.
  - Under `Posture.Hold` (`wheel_on_hold`): filter eligible enemy candidates by the physical enter gate (`frontage_clearance <= wheel_threat_enter_m`) FIRST, apply exit hysteresis (`wheel_threat_exit_m`) to an existing `focus_enemy` independently, and rank/switch among physically eligible candidates using `threat_distance` + `focus_switch_margin_m`.
  - Under `Posture.Advance` / `Engage`: rank non-contacting enemies using `threat_distance` + `focus_switch_margin_m` (tie-break: centroid distance, then lowest index).
  - **Joint angular + translation wheel budget**: keep full translation stop for sharp turns (`abs(wanted) >= wheel_stop_angle_rad`, content-driven e.g. `60°`), and for moderate turns (`0 < abs(wanted) < wheel_stop_angle_rad`) allocate `slot_budget` jointly across `(omega, speed)` (`speed + abs(omega) * max_radius <= slot_budget`) so turning formations still make steady closing progress instead of stalling at 25°.
- **Layer 3 (`ai.pmr`)**:
  - Add directional `threat_dist_cache` (`threat(i, j) != threat(j, i)`) and `threat_nearest_enemy` / `threat_nearest_dist` alongside untouched `body_nearest_enemy` / `body_nearest_clear`.
  - In `engage_sector_retarget_target`: handle dead targets and physical contact (`body_clear <= contact_clear_m`) first; for non-contacting retargets (including `urgent_flank`), require genuine improvement in the **same** metric (`near_threat + exec.waypoint_reissue_m < cur_threat`, or `cur_phys_clear > exec.self_defense_m + exec.waypoint_reissue_m && near_threat < cur_threat`).
  - Audit and align `evaluate_screen_retention`, `compute_screen_order`, `compute_reinforce_order`, `EngageSector` retention/invalidation, and fallback reassignment so none silently bypass the hysteresis or mix physical vs. threat selectors.

### 2. Dynamic Formation Reshaping, Atomic Orders, Wire v18 & Save v18
- **Authoritative `world::Formation` state (persisted in Save v18 & hashed in `world::digest`)**:
  - `columns: int` — active packed file count (`1..member_count`), initialized to `min(shape.columns, member_count)`.
  - `ordered_columns: int` — commander-requested frontage (`1..member_count`), initialized to `columns`.
  - `min_compact_ranks: int` — depth floor latched at spawn or explicit effective `ordered_columns` change: `if profile.compact_min_ranks <= 0 then 0 else min(profile.compact_min_ranks, max(1, alive / ordered_columns))` (integer floor division of **complete** initial ranks so e.g. 51 men reshaped to 50 columns latches `1` and does not immediately contract to 26 columns).
  - `march_mode: MarchMode` (`Wheel`, `Lateral`) — latched when a `March` order is applied.
  - `has_target_facing: bool` and `target_facing: f32` (`0.0` when `false`, finite canonical angle in `[-pi, pi]` when `true`).
- **Content-defined width/depth bounds & shared footprint fit**:
  - Content fields in `companies.json` (`min_columns`, `max_width_share_of_field` or `max_width_m`, `reshape_step_share`) feed one shared `clamp_columns(w, form_idx, requested)` helper used by `orders::apply`, `ai.pmr`, and client preview so a 1,000-man formation can never request an impossible 999 m line on a 320 m field.
- **Separate structural vs. runtime dimensions in Save v18 (`core/save/header.pmr`, `core/save/battle.pmr`)**:
  - Bump Save `VERSION` `17 -> 18`.
  - Keep structural `shape_columns` in the save stream for edited-content compatibility validation (`shape_columns == want_columns`), and serialize runtime `columns`, `ordered_columns`, `min_compact_ranks`, `march_mode`, `has_target_facing`, `target_facing` separately with fail-closed validation (`1 <= columns <= ordered_columns <= member_count`, valid `march_mode`, finite canonical `target_facing` when `has_target_facing` else `0.0`, valid `min_compact_ranks`). Do NOT reject `columns > alive` (casualties can occur between compaction ticks and dead formations retain state).
  - Rebuild slot coordinates from runtime `columns` before AI restore. Derived per-tick directives (`shifting`, `any_contact`, `wrap_active`, `wrap_enemy`, `wrap_box`, `wrap_contact_x/y`, `wrap_leash_m`, `withdrawing`) are NOT persisted and are cleared/recomputed each tick (`L-WOHG5J7H6X2YY4HE`, poisoned-transient tested).
- **`SlotCoord.of(shape, columns, slot_index)` & preallocated scratch**:
  - Takes explicit `columns`; preallocate `world.compaction_next` and deterministic sort/donor scratch buffers sized to `max_member_count` once at `World.spawn` (zero per-tick heap allocations).
- **Orders (`core/battle/orders.pmr`)**:
  - Support optional atomic `columns` on `March`, `Hold`, and `Engage`, plus host-evaluated relative `Reshape` for player `[` / `]` hotkeys:
    ```pomar
    pub enum Aim {
        March   { x: f32, y: f32, columns: int, has_facing: bool, facing: f32 },
        Hold    { columns: int },
        Engage  { target: int, columns: int },
        Reshape { delta: int }, // +1 widen, -1 narrow (host-evaluated against authoritative ordered_columns)
    }
    ```
  - `columns == 0` means keep current `ordered_columns`. Repeated identical width requests are no-ops (never repack or relatch `min_compact_ranks`). `Reshape` preserves the formation's current `ordered`/`held`/`assigned_enemy`/destination state.
  - Deliberate reshape (`repack_formation`) runs deterministic O(M log M) rank-band + `across`-sort reassignment (reserving live player slots uniquely within `[0, member_count)` and recomputing coordinates for all live members).
- **Wire Protocol v18 (`core/net/handshake.pmr`, `uplink.pmr`, `session.pmr`, `lockstep.pmr`)**:
  - Bump `core/net/handshake.pmr::VERSION` `17 -> 18` independently of Save v18.
  - Share `uplink::put_order` / `uplink::get_order` between `uplink` and `lockstep`.
  - Append-only `OrderKind`:
    - `0 = March` (8 bytes: legacy position-only move)
    - `1 = Hold` (8 bytes)
    - `2 = Engage` (8 bytes)
    - `3 = FormMarch` (12 bytes: base 8 bytes + `columns: u16`, `flags: u8` (`FLAG_HAS_FACING = 1`, reserved bits must be 0), `facing: u8` (`melee::face_of`, must be 0 when `!has_facing`))
    - `4 = Reshape` (8 bytes: `x_steps = 1` widen or `2` narrow, `y_steps = 0`)
  - Validate ranges, reserved flags, and truncation fail-closed before application while preserving order-number acknowledgement semantics for semantically refused orders.
- **AI dynamic & prospective footprints (`core/battle/ai.pmr`, `content/battle/ai.json`)**:
  - Recompute live `foot_half_w[i]` / `foot_depth[i]` from runtime `form.columns`, `snap_alive[i]`, and deepest occupied rank every decision tick.
  - Add pure `prospective_footprint(alive, target_columns, shape, max_radius)` evaluated BEFORE corridor feasibility checks (`ClearWing` / `PassWing` / `ScreenFlank`), lane spacing (`FrontLine` / `HoldLine`), and B4 revalidation so corridors aren't rejected on stale wide widths and widening lines don't overlap friendly neighbors.
  - Deduplicate full desired state (`aim`, `columns`, `has_facing`, `facing`) in `emit_order`, and emit atomic `Hold { columns }` / `Engage { target, columns }` when restoring width on `FlankStrike` or `HoldLine`.

### 3. Turn-in-Place Lateral Shift ("Sideways Move")
- **Mode latch (`MarchMode.Lateral` vs `MarchMode.Wheel`)**:
  - Latched once on `orders::apply(March)` from `dist = hypot(goal_x - x, goal_y - y)` and active width `width_m`:
    - `Lateral` when `profile.lateral_shift_max_m > 0.0` AND `dist > 0.0` AND `dist <= min(profile.lateral_shift_max_m, max(profile.lateral_shift_min_m, width_m * profile.lateral_shift_width_mult))` AND (`!has_facing` OR `abs(angle_diff(heading, facing)) <= profile.lateral_max_turn_rad`).
    - Otherwise `Wheel`.
- **Lateral shift kinematics (`company.pmr` + `sim.pmr`)**:
  - Under `Posture.March` + `MarchMode.Lateral`:
    - Translate anchor directly along `(goal_x - x, goal_y - y) / dist` at `snap.pace * profile.lateral_pace`, obeying travel-aligned cohesion lag (never applying travel-bearing slowdown to preserved facing).
    - Keep `heading` fixed (or gently align toward `target_facing` if `has_facing` was set, within `max_omega` and `slot_budget`). Handle `dist <= eps` cleanly without division by zero.
    - Derived `formation.shifting = true` lets foot soldiers without an immediate melee target turn in place to face movement velocity `(vel_x, vel_y)` while moving above `profile.lateral_face_speed_m` (e.g. `0.35 m/s`), restoring `formation.dir` upon settling. Mounted riders keep `melee::HorseHeading.step`.
  - Under `Posture.March` + `MarchMode.Wheel`:
    - Normal wheel-and-march with joint moderate-angle progress; on arrival within `arrival_distance`, if `has_target_facing`, rotate smoothly in place onto `target_facing` before halting.
- **AI compatibility**:
  - B3 stall detection in `ai.pmr` is mode-aware: `MarchMode.Lateral` NEVER gets the large-bearing-error wheeling exemption and accumulates normal stall time when blocked.
  - AI `March` legs where alignment matters (`FrontLine`, `FlankStage`, `ScreenFlank`) supply explicit `has_facing = true, facing = intended_heading` so short 16 m AI waypoints turn onto the tactical line rather than staying sideways.

### 4. Cross-File Casualty Gap Compaction
- **Execution order**: Run `compact_formation` at the start of `company::step` BEFORE Pass 1 computes `company_snaps` (`box`, `max_radius`, `cohesion_lag`, wheel speed) so motion snapshot and slot coordinates agree strictly within the same tick.
- **Cadence & target width**:
  - Runs on `close_ranks_ticks` cadence (`0.5 s` `professional_line`, `0.75 s` `cavalry_wing`, `1.5 s` `levy_mob`, `0` disabled for `brawl`) when `alive < member_count`.
  - `eff_min_ranks = min(profile.compact_min_ranks, form.min_compact_ranks)`.
  - If `eff_min_ranks > 0` and `alive < form.ordered_columns * eff_min_ranks`:
    `target_columns = clamp((alive + eff_min_ranks - 1) / eff_min_ranks, profile.min_columns, min(form.ordered_columns, alive))`
  - Else `target_columns = min(form.ordered_columns, alive)`.
  - Keep `ordered_columns` unchanged across casualty contractions.
- **Two-stage packing (zero duel disruption, O(M) donor indexing)**:
  1. **Within-file closing**: Pull surviving rear soldiers forward into vacant slots in their own column, reserving live player slots.
  2. **Cross-file gap fill / column contraction**:
     - If `target_columns != form.columns`:
       - **Bounded lateral anchor recentering**: ONLY when `!ordered && !held` (never moves an active `March` goal or an anchored `Hold`!), shift `(form.x, form.y)` laterally toward the occupied `across` center of **eligible non-player AI survivors** only, capped per compaction tick (`<= profile.recenter_max_m`, clamped to field bounds).
       - **Duel-preserving contraction**: partition live AI soldiers into pinned front fighters (front rank or active duel target within `reach + 2.0 m`, kept in left-to-right order) vs. uncommitted survivors, fill front slots with pinned fighters first, then remaining slots deterministically; reserve live player slots uniquely within `[0, member_count)` and recompute `(slot_x, slot_y)` for every live member.
     - Else (`target_columns == form.columns`) if any file is vacant/front-hollow while deeper files hold spare uncommitted rear ranks:
       - Build O(M) per-column occupancy & deepest-uncommitted-donor index, then fill hollow files from the nearest uncommitted rear-rank AI donor (highest rank, smallest `|donor_col - vacant_col|`, lowest agent index). Never pulls an actively fighting front soldier out of its duel.

### 5. Rome: Total War–Style Full-Formation Contact Wrap & Clean Withdrawal
- **Pass 1 sensing & separate `wrap_enemy` (`company.pmr`)**:
  - Keep directional `front_contact` (120° forward cone) strictly for `front_lead` and `in_clash` (`front_share >= profile.clash_lock_share`, preserving `test_flank_and_rear_contact_do_not_lock_heading_or_advance_front_lead`).
  - Add `any_contact`, per-enemy contact counts, deterministic `wrap_enemy` selection (with hysteresis for current live `wrap_enemy` while still in contact; immediate clear if dead or zero contact), and exact **contact centroid** `(wrap_contact_x, wrap_contact_y)` of contacting enemies on `wrap_enemy`.
- **Coherent engagement state machine & soft hinging (`company.pmr`)**:
  - `has_contact = front_share >= contact_exit_share || any_contact >= profile.wrap_min_contacts`.
  - Enter `Posture.Engaged` on `front_share >= contact_enter_share || any_contact >= profile.wrap_min_contacts` for `contact_enter_ticks`; exit coherently when `!has_contact` for `contact_exit_ticks`.
  - During `Posture.Engaged`, when `front_share < profile.clash_lock_share` (partial/corner contact), allow soft hinging (`wrap_wheel_scale * max_omega`) and gentle press (`press_pace`) toward `wrap_enemy`'s body/contact centroid.
  - Derived per-tick wrap directive (not persisted, zeroed for `brawl` and `March`):
    - `wrap_active`: `wrap_enemy >= 0` and `(posture == Engaged || (posture == Hold && any_contact >= profile.wrap_min_contacts))` and `wrap_leash_m > 0.0` (works on held levies even with `wheel_on_hold = false`!).
    - `wrap_box`: `w.company_snaps[wrap_enemy].box`, plus fallback `(wrap_contact_x, wrap_contact_y)`.
    - `wrap_leash_m`: `profile.leash_hold_wrap_m` on `Hold`, `profile.leash_wrap_m` on `Engaged`/`Advance`.
- **Parallel Layer 1 wrap steering (`sim.pmr`)**:
  - **Eligibility (`can_wrap`)**:
    - `active_ranks == 0` (`levy_mob`, `cavalry_wing`): all ranks wrap.
    - `active_ranks > 0` (`professional_line`): front `active_ranks` ranks PLUS outer flank files (`col < wrap_flank_files || col >= columns - wrap_flank_files` when `columns > 2 * wrap_flank_files`, else front `active_ranks` + immediate self-defense so narrow professional blocks don't turn into unrestricted mobs).
  - **Single-leash O(1) `wrap_flow_point`**:
    - Project soldier `(x, y)` onto `wrap_box` via `geometry::nearest_point_on_box` in the enemy OBB's local frame.
    - Fallback when soldier is inside `wrap_box` or `wrap_box` is degenerate (`half_w < 0.5 && half_d < 0.5`): aim toward `(wrap_contact_x, wrap_contact_y)`.
    - Add deterministic local-frame flank curl offset so overhanging wing files smoothly envelop around the enemy's flanks rather than dogpiling a corner.
    - Clamp BOTH flow target AND melee target acquisition/retention strictly against ONE slot-centered leash disk (`dist_to_slot <= eff_leash`), rejecting unreachable targets at acquisition time!
- **Clean disengagement on `March` / `Hold` withdrawal**:
  - Honor any active wind-up (`wind_ticks > 0`) through impact.
  - Once not winding up, immediately re-evaluate existing targets against the current posture's leash:
    - Under `Posture.March` (`withdrawing = true`), drop targets beyond immediate weapon `reach` and prioritize marching back to `(slot_x, slot_y)` over initiating new pursuits.
    - Under `Posture.Hold`, drop targets beyond `leash_hold_wrap_m` (or `leash_m` if not wrapping) so soldiers pull back cleanly into the anchored perimeter.

### 6. Player Hold-and-Drag UX, `[`/`]` Keys & Grounded Preview Marks
- **Persistent drag gesture state machine (`client/controls.pmr`, `client/command.pmr`, `client/main.pmr`, `client/served.pmr`)**:
  - Dedicated `DragState` separate from one-frame `Ask` so selection/other asks never eat drag events.
  - On `march` press: raycast ground via `camera::ground_at` (crosshair or freed cursor); if valid on field, arm drag at `P0`; if sky/off-field, reject cleanly.
  - Cancel BEFORE release on `Escape`, `window.focus_lost`, UI ownership takeover, selection change, avatar/camera transition, or disconnect.
  - On release:
    - Tap (`!exceeded`, including same-frame press+release): emit standard `OrderKind.March(P0)`.
    - Drag (`exceeded` and valid ground `P1` on field):
      - Front-rank anchor center = `(P0 + P1) * 0.5` (depth extends backward matching `SlotCoord.of`).
      - Columns = `clamp(round(|P1 - P0| / spacing) + 1, min_cols, est_alive)` (using agreed battle content shape spacing & field-fit bounds; normalized authoritatively by host on apply).
      - Forward facing normal (matching `camera.pmr` right = field `+Y` when looking `+X`): `(dy, -dx)` normalized (`atan2(-dx, dy)`), so left-to-right drag always faces **away** from the player across all camera headings!
      - Emit `OrderKind.FormMarch(center, columns, has_facing = true, facing)`.
    - Invalid release (sky/off-field after `exceeded`): cancel/refuse (never downgrade an invalid drag to a tap).
  - **`[` / `]` quick width hotkeys**: bound as `narrow_formation` / `widen_formation` in `content/render/controls.json` AND documented in `content/render/card.json` (plus updated `march` row), emitting host-evaluated `OrderKind.Reshape` (`narrow` / `widen`).
  - **Minimal grounded preview pegs (`client/marks.pmr`, `content/render/marks.json`, `client/served.pmr`)**: render low grounded front-edge & depth corner pegs + short center facing tick while drag exceeds threshold (`D-L4D3JETRYKL32WPX`), sizing `marks_most` appropriately.

---

## Owner Decisions (Locked In)
1. **Player reshape UX (`1:a`)**: Hold-and-drag `F` + minimal grounded preview pegs + `[`/`]` host-evaluated quick widen/narrow hotkeys.
2. **Lateral shift trigger (`2:a`)**: Automatic distance-bounded `MarchMode.Lateral` latched per `March` order, foot turn-in-place to velocity in transit and restore facing on settle, mounted `HorseTurn` preserved.
3. **Casualty compaction curve (`3:a`)**: Maintain ordered frontage while `alive >= ordered_columns * eff_min_ranks` (cross-file refill from nearest uncommitted rear ranks), then contract smoothly with bounded lateral recentering (excluding active March & anchored Hold).
4. **Contact wrap discipline (`4:a`)**: Discipline-scaled Rome TW wrap (`professional_line` front + outer flank files; `levy_mob` & `cavalry_wing` all ranks; `Hold` anchored local wrap; `brawl` untouched).
5. **Pre-implementation review (`5:a`)**: Completed Astra 6.3 (`high`) architectural review (archived on dert at `http://10.11.1.21:8766/_/s/kku7in4u3o`); all Critical, High, and Medium findings incorporated above before entering `execute`.
