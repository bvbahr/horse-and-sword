# Design — Layer 1: Individual Combat Soldier Brains (`slice/s-soldier-brains`)

> Revised after read-only Astra 6.3 (`high`) design review (`soldier-brains/design-review-astra.md` on the project dert shelf). All Critical (C1–C6), High (H1–H9), and Medium findings are resolved below.

## Problem

Layers 4, 3, and 2 now give armies operational plans (`ai_plan.pmr`), coordinated tactical execution (`ai.pmr`), and fluid formations (`company.pmr`). Beneath them, however, **Layer 1 (`core/battle/sim.pmr` + `core/battle/melee.pmr`) still runs one identical combat brain for every AI soldier on the field**:

1. **Single global judgment table**: `rabble`, `spearman`, `swordsman`, `household_guard`, `swordsman_bare`, and `horseman` all share five global constants in `content/battle/melee.json` (`read_chance = 0.35`, `read_change_chance = 0.60`, `see_chance = 0.35`, `guard_hold_ms = 1200`, `guard_commit_ms = 450`).
2. **No role, weapon, or kit differentiation**:
   - `melee::pick` chooses uniformly among offered (or unblocked) aims with no weapon cadence or preference.
   - No fighter raises a proactive/ready guard when approaching or between blows, nor distinguishes shielded wall discipline from unshielded bare dueling (`swordsman_bare`).
   - Blocking an enemy blow creates zero tactical follow-through (no riposte priority).
   - Target acquisition (`nearest_enemy_in`) uses pure Euclidean distance, ignoring active attackers (`threat_attacker`), front-arc continuity, and anti-cavalry priority for spears.
3. **No cavalry charge cycle**: Mounted `horseman` units slam on the brakes (`want_x = 0, want_y = 0`) at `dist <= 1.6 m` (`sim.pmr:578`) and zero velocity during `wind > 0` (`sim.pmr:529`), fighting as stationary infantry turrets instead of executing lance passes, break-off wheels, and re-charges.
4. **Player–AI constraint asymmetries**:
   - **Cocking & feinting**: Players can draw back a blow (`w.cocked`), hold it under `stance_share`, switch aim (feint past `change_grace_ms`), and pay cooldown from release (`fight.pmr:424`). AI can only launch immediate wind-ups.
   - **On-foot turn rate**: AI foot soldiers snap `face_x/face_y` 180 degrees in a single tick (`sim.pmr:574`), erasing real flanking windows against shielded formations, while players turn at camera speed and horses turn at `mounted_pivot_deg_s`.
   - **Mounted wind-up braking**: Both player riders (`sim.pmr:150-156`, `client/served.pmr:1105`) and AI riders (`sim.pmr:529`) freeze drive to zero during `wind > 0`, making riding lance passes impossible for both sides.

---

## Architectural Boundaries & Non-Collisions

1. **`D-KFSHJL3IKMMU7E5P` & `slice/actor-skills` (`U-2HTHZVYAUZKES26M`)**:
   - Layer 1 brains **never** modify blow damage, health, armour, max speed, acceleration, reach, or weapon cooldown by troop tier. Every brain fights under the exact same physical and melee rules.
   - All judgment probabilities and guard timings pass through a pure deterministic **skill-modulation seam** (`brain::SkillMod`, neutral identity `brain::NEUTRAL_SKILL` today), applied once per decision while keeping explicitly disabled (`0.0`) behaviors at zero. `core/battle/brain.pmr` stays strictly independent of `world.pmr` (zero module cycles); the `World` lookup adapter lives in `world.pmr` (`world::brain_of`, `world::skill_for`). When `slice/actor-skills` merges Model C person-owned proficiency, it supplies per-agent `SkillMod` values through that adapter (exact Model C contract to be confirmed when `actor-skills` executes).
2. **`slice/s-arms-length` (`U-YSXROH2DZUKYP4PQ`)**:
   - Do not modify infantry melee standoff mechanics; preserve existing `profile.standoff_ratio` in `Point.leashed_fight_point`.
3. **`D-BO75YJHZJRGPGLYU` & `D-JFDQ6A6CB3YQXBCW`**:
   - Preserve serial wind-up reading (`read_wind_ups`, `defend_thrown`, `foresee_stops`), the **one-throw-per-blow rule** (including across AI cock -> release), and target-locked AI wind-up telegraphing (`falls_on`). This slice fulfils `D-BO75YJHZJRGPGLYU`'s explicit deferral to move AI judgment parameters to per-troop brains.
4. **Layer 2 (`company.pmr`) & Layer 3 (`ai.pmr`) obedience**:
   - Individual brains remain strictly subordinate to Formation directives (`Posture`, `formation.held`, `formation.withdrawing`, `eff_leash`, `is_rear`, `can_wrap`). Autonomous cavalry charging is permitted ONLY in `Posture.Advance`, `Posture.Engaged`, or `Manoeuvre.Brawl` (with `not formation.held` and `not formation.withdrawing`), and never silently enlarges the Formation leash.
5. **Terminology**:
   - All new code, types, comments, and documentation use `Formation` (keeping existing `companies.json` / `CompanyProfile` schema untouched for backwards compatibility).

---

## Approach

### 1. Content Model & Single Source of Truth

#### A. New `content/battle/brains.json` (`core/battle/brain.pmr`)
Loaded and hashed in `Content.load` right after `melee::Rules.load` (so aim names and `wind_up_ms` / `change_grace_ms` / `cock_hold_ms` bounds validate fail-closed against `melee.json`). Restart-only on hot reload (just like `melee.json` and `companies.json`). `brain.pmr` imports only `melee`, `trig`, `content/digest`, and `content/reader` — never `world`.

```pomar
pub enum BrainStyle {
    RabbleMob,
    SpearLine,
    SwordShield,
    BareFighter,
    ShockCavalry,
    // Extension seam for future ranged slices once ranged weapons/ammo exist:
    // Skirmisher, Archer
}
```

Every `BrainProfile` is range- and cross-field-validated at load time (converted once to ticks/fixed-point `1/2^24` steps/precomputed rotation trig; any converted tick count that exceeds its persisted storage width — `u16` max `65535`, `u8` max `255` — fails closed at load time rather than silently clamping):

| Field | Range & Cross-Field Validation | Purpose |
|---|---|---|
| `id` | unique non-empty text | Referenced by `units.json` `"brain"` |
| `style` | `rabble_mob`, `spear_line`, `sword_shield`, `bare_fighter`, `shock_cavalry` | Role fighting policy (zero hardcoded unit IDs) |
| `read_chance` | `[0.0, 1.0]` | Base chance to read an incoming blow and raise answering guard |
| `read_change_chance` | `[0.0, 1.0]` | Chance to re-read a feinted blow released on a changed aim past grace |
| `see_chance` | `[0.0, 1.0]` | Base chance to notice foe's guard and choose an unblocked aim |
| `guard_hold_ms` | `[max(melee.wind_up_ms, melee.change_grace_ms), 60000]` | Guard duration (`guard_hold_ticks <= 65535`) |
| `guard_commit_ms` | `[melee.wind_up_ms, guard_hold_ms]` | Max reactive guard commitment before dropping to swing |
| `proactive_guard_chance` | `[0.0, 1.0]` | Chance per cadence tick to raise ready guard |
| `proactive_guard_range_m` | `[0.0, 20.0]` (`0.0` disables) | Distance envelope for ready-guard approach |
| `proactive_guard_every_s` | `0.0` or `>= 0.5 tick`; **required `> 0.0` when `proactive_guard_chance > 0.0 and proactive_guard_range_m > 0.0`** | Deterministic cadence between proactive-guard rolls (never modulo zero) |
| `proactive_requires_shield` | `bool` | Runtime kit gate: when true, ready guard activates only if `unit.shield` is true (keeps `bench/trials` `without-shield` stripped troops valid!) |
| `riposte_window_ms` | `[0, 5000]` (`0` disables; converted `u16 <= 65535`) | Counter-strike window after blocking an enemy blow |
| `riposte_see_bonus` | `[0.0, 1.0]` | Additive bonus to `see_chance` (clamped `<= 1.0`) during riposte |
| `feint_chance` | `[0.0, 1.0]` (`0.0` disables) | Chance to cock (`w.cocked`) instead of immediate wind-up (weapon must offer `>= 2` aims) |
| `feint_hold_min_ms` | `0` when `feint_chance == 0.0`; else `feint_hold_min_ticks > melee.change_grace_ticks` and `< melee.hold_ticks` | Minimum AI cock hold duration (real feints strictly exceed grace) |
| `feint_hold_max_ms` | `[feint_hold_min_ms, ...]` with `feint_hold_max_ticks < melee.hold_ticks` and `<= 65535` | Maximum AI cock hold duration |
| `feint_switch_chance` | `[0.0, 1.0]` (`0.0` required or ignored when `feint_chance == 0.0`) | Chance at release to switch to an offered aim different from the cocked aim |
| `aim_weights` | required entry per aim of `melee.json` (no unknown/missing aims), each `[0.01, 100.0]` | Strike preference weights (converted to positive integer weights at load time) |
| `foot_turn_deg_s` | `0.0` or `[45.0, 1440.0]` (`0.0` = instant snap) | On-foot AI facing turn-rate cap (precomputed `cos`/`sin` per tick!) |
| `guard_turn_scale` | `[0.1, 1.0]` | Foot turn-rate multiplier while guarding or cocked (precomputed `cos`/`sin` per tick!) |
| `target_threat_bonus_m` | `[0.0, 20.0]` | Distance-equivalent scoring bonus for active `threat_attacker` |
| `target_front_bonus_m` | `[0.0, 20.0]` | Distance-equivalent scoring bonus for enemies inside front arc |
| `target_mounted_bonus_m` | `[0.0, 20.0]` | Distance-equivalent scoring bonus for mounted enemies |
| `charge` | `ChargeSpec` required iff `style == ShockCavalry`, forbidden otherwise | Complete mounted charge-pass-breakoff-wheel specification |

**Complete `ChargeSpec` schema** (all distances in metres, speeds in m/s, times in seconds, angles in deg/s, fail-closed cross-validated):

| Field | Range & Invariant | Meaning |
|---|---|---|
| `trigger_min_m` | `[0.5, 30.0]` | Minimum distance to initiate a fresh `Charge` from `Ride` |
| `trigger_max_m` | `[trigger_min_m + 0.5, 60.0]` | Maximum distance to initiate `Charge` |
| `acquire_lead_m` | `[0.0, 12.0]` | Extra target-acquisition lead distance during `Advance` while on slot (`<= acquire_range` total) |
| `acquire_every_ticks` | `[1, 30]` | Faster target polling cadence while riding in `Advance`/`Engaged` |
| `min_speed_mps` | `[0.5, 30.0]` | Minimum closing speed for led charge wind-up |
| `pass_offset_m` | `[0.2, 3.0]` | Glancing lateral pass offset from target center (must leave viable margin inside lance reach) |
| `pass_through_m` | `[1.0, 20.0]` | Forward carry distance past target when constructing the pass vector |
| `lead_reach_margin` | `[0.5, 0.98]` | Conservative reach fraction for 2D impact prediction |
| `lead_arc_margin_deg` | `[0.0, 30.0]` | Conservative half-arc safety margin for 2D impact prediction |
| `overshoot_m` | `[0.1, 5.0]` | Distance past target along `charge_dir` triggering `BreakOff` |
| `break_off_s` | `[0.2, 15.0]` (`u16` ticks `>= 1`) | Maximum duration of sweeping `BreakOff` wheel |
| `wheel_turn_deg_s` | `[30.0, 360.0]` | Smooth angular turn rate during `BreakOff` wheel (prevents brake-and-reverse) |
| `reform_dist_m` | `[trigger_min_m, 30.0]` | Target separation distance from contact during `BreakOff` |
| `max_charge_s` | `[0.5, 20.0]` (`u16` ticks `>= 1`) | Hard timeout on `Charge` so chasing a kiting foe always recovers |
| `stuck_speed_mps` | `[0.1, min_speed_mps]` | Forward-progress speed threshold for stuck detection |
| `stuck_timeout_s` | `[0.1, 10.0]` (`u8` ticks `1..255`) | Consecutive slow ticks in `Charge` or `BreakOff` before entering `Melee` |
| `melee_fallback_s` | `[0.2, 15.0]` (`u16` ticks `>= 1`) | Close-quarters `Melee` window when pinned before attempting `BreakOff` |

#### B. `content/battle/units.json` & Kit Validity
- Each troop adds a required `"brain": "<id>"` binding validated against `brains.json`.
- Kit cross-validation at load time:
  - `style == BrainStyle.ShockCavalry` requires `mounted == true` on all sets and captain (fail-closed!).
  - Foot styles (`RabbleMob`, `SpearLine`, `SwordShield`, `BareFighter`) forbid `mounted == true` unless explicitly allowed; keeping `ShockCavalry` for mounted kits cleanly prevents misconfiguration.
  - **Crucial `bench/trials` compatibility**: `SpearLine` and `SwordShield` do **NOT** fail load if a kit lacks a shield (`bench/trials/plan.pmr:238-291` dynamically strips `round_shield` to measure `without-shield`); instead, `proactive_requires_shield = true` disables shield-wall ready guards automatically on shieldless kits at runtime!
- Shipped bindings: `rabble -> rabble_mob`, `spearman -> levy_spear`, `swordsman -> retainer_sword`, `household_guard -> guard_duelist`, `swordsman_bare -> bare_duelist`, `horseman -> shock_cavalry`.

#### C. `content/battle/melee.json` Single Source of Truth (Owner Call #5)
- Remove the 5 AI-only judgment keys (`read_chance`, `read_change_chance`, `see_chance`, `guard_hold_ms`, `guard_commit_ms`) from `melee.json` (none are read by clients; `content/net/scenarios/melee.json`'s separate bot `guard_hold_ms` is untouched).
- Bound `change_grace_ms` in `melee::Rules.read` to `[0, HOLD_MOST_MS]` (with cross-file validation `brain.guard_hold_ms >= melee.change_grace_ms` when loading `brains.json`).
- Add `mounted_swing_drive_share` (`[0.0, 1.0]`, default `1.0`) — shared identically by player riders and AI horsemen.
- (Only if Owner Call #2 selects kinetic damage): add forward-speed-gated kinetic charge parameters to `melee.json`.

#### D. `world::retune` Safety
- `brains.json` is restart-only (`applies_live("brains") == false`), matching `companies.json` and `melee.json`.
- `world::retune` refuses changing a troop's `brain` binding by ID (preserving retained brain indices across unrelated edits).
- If a live `items.json` / `units.json` edit changes a unit's weapon so a currently `cocked` AI or player aim is no longer offered by the new weapon, `retune` rejects the edit atomically (or safely cancels the affected cock + clears any defender tracking that uncommitted cock — verified via `dev/battle/reload_test.pmr`).

---

### 2. Veterancy & Skill Integration Seam (`brain::SkillMod`)

In `core/battle/brain.pmr` (pure, zero `world` dependency):
```pomar
pub struct SkillMod {
    pub read_scale:       f32,   // applied once to read_chance & read_change_chance
    pub see_scale:        f32,   // applied once to see_chance & proactive_guard_chance
    pub feint_scale:      f32,   // applied once to feint_chance & feint_switch_chance
    pub guard_hold_scale: f32,   // applied once to guard_hold_ticks (commit clamped <= hold)
}

pub let NEUTRAL_SKILL = SkillMod(read_scale = 1.0, see_scale = 1.0, feint_scale = 1.0, guard_hold_scale = 1.0)
```
Composition rules:
- Explicitly disabled base chances (`base_steps == 0`) ALWAYS stay `0` regardless of `scale`.
- Riposte bonus composes once: `effective_steps(base_steps, skill.see_scale) + riposte_see_bonus_steps`, clamped `[0, 1 << 24]` (so proficiency is applied once to the base chance, never compounded).
- `guard_hold_ticks = clamp(round(base_hold * skill.guard_hold_scale), rules.wind_up_ticks, HOLD_MOST_TICKS)`; `guard_commit_ticks = clamp(base_commit, rules.wind_up_ticks, guard_hold_ticks)` (commitment never scales above hold).
- `world::skill_for(w: *World, agent: int) -> brain::SkillMod` returns `brain::NEUTRAL_SKILL` today; `slice/actor-skills` plugs Model C person proficiency into this single adapter once its contract is finalized.

---

### 3. Exact Mutual Exclusion, Parallel Read Contract & Serial `resolve` Order

#### A. Combat-State Mutual Exclusion Invariant
Every live agent is in at most ONE active combat state at every tick boundary:
`Idle`, `Guarding (guard >= 0)`, `Cocked (cocked > 0)`, or `Winding (wind > 0)`.
- **Fix C3**: `watches(w, victim, attacker)` rejects `w.cocked[victim] > 0` alongside `w.wind[victim] > 0`, `w.blow[victim] >= 0`, `w.swing_ended[victim]`, dead, and player agents. Applies identically to AI-originated `defend_threat` and player-originated `fight::hear` (`defend_thrown` returns `NotAsked`).
- On death (`w.health[victim] <= 0.0` in `sim::resolve` or `fight::judge_*`): call `world::clear_combat(mut w, victim)` (preserving `kill_blow`, `kill_from`, `stopped`, `victim` for rendering) so dead agents never carry stale `cocked`, `feint_hold`, `drawn_foe`, `riposte_left`, or `charge_*` state into saves!
- On every `steer` path (live, dead, player, AI, cancelled): explicitly reset all per-tick steer intents (`swing_started`, `swing_ended`, `drop_guard`, `want_guard = -1`, `cock_started`, `swing_from_cock`, `swing_changed`).

#### B. Parallel `sim::steer` Cross-Agent Read Whitelist (Fix C5)
`sim::steer` runs across arbitrary worker chunks (`1t == 4t` bit-identical):
- **Allowed cross-agent reads (`other != agent`)**: `w.x[other]`, `w.y[other]`, `w.vel_x[other]`, `w.vel_y[other]`, `w.health[other]`, `w.side[other]`, `w.kind[other]`, `w.guard[other]`, plus immutable content tables and `w.formations[...]` directives.
- **Forbidden cross-agent reads in `steer`**: `target`, `face_x/y`, `arc_x/y`, `heading`, `wind`, `swing`, `cocked`, `cooldown`, `riposte_left`, `feint_hold`, `drawn_foe`, `drawn_guard`, `charge_*`, `threat_*`, or any per-tick steer intent. `threat_expired` is NEVER called in `steer`.
- **Allowed self-only reads/writes (`[agent]`)**: all own state; writes ONLY to own `[agent]` entries (never mutating `w.guard[agent]`, `w.guard_left[agent]`, `w.guard_commit[agent]`, `w.threat_land[agent]`, `w.threat_attacker[agent]`, which are exclusively mutated in serial `sim::resolve`).

#### C. Exact Serial `sim::resolve` Phase Order (Fix C1, H5, H6)
1. **`commit_guard_drops(mut w)`**: Agents with `drop_guard[agent]` (entering a direct swing or cock) drop `guard = -1`, `guard_left = 0`, `guard_commit = 0`, `threat_land = -1`, `threat_attacker = -1`.
2. **Resolve impacts (`w.blow[agent] >= 0`)**:
   - Land blow via `sim::land` (or queue into `w.at_avatars` for host-judged avatars).
   - If `stopped == true` (AI victim blocked AI attacker): call shared `sim::on_block(mut w, victim, tick)` to grant `riposte_left`.
   - If `w.health[victim] <= 0.0`: clear dead victim's combat state (leaving `kill_blow`, `kill_from` intact).
   - Clear `threat_*`/`guard_commit` on `victim` when `w.threat_attacker[victim] == agent`.
3. **Capture `guard_at_impact`**: Copy `w.guard[agent]` -> `w.guard_at_impact[agent]`, `w.guard_at_impact_tick = tick` (strictly capturing guards active at impact, before expiry or newly raised ready guards!).
4. **`lower_guards(mut w, tick)`**:
   - Decrement `guard_commit`.
   - Check `threat_expired(w, agent, tick)`: for `cur_land == 0` and `cur_attacker >= 0`, expired iff `w.health[cur_attacker] <= 0.0` OR (`w.cocked[cur_attacker] == 0` AND **`not w.swing_from_cock[cur_attacker]`**). Thus a **cancelled** AI cock expires the defender's uncommitted threat immediately, while a **released** AI cock preserves the defender's tracked state through Step 6!
   - Decrement `guard_left`; expire guard when `0`.
5. **`commit_want_guards(mut w)`** *(after impacts & `lower_guards`, before `read_wind_ups`)*:
   - For live AI agents with `want_guard[agent] >= 0`, `guard[agent] < 0`, `wind[agent] == 0`, `cocked[agent] == 0`, `not swing_started[agent]`:
     - Set `guard = want_guard`, `guard_left = eff_hold`, `guard_commit = 0`, `threat_land = -1`, `threat_attacker = -1`.
   - First effective blocking tick and first `stance_share`-slowed tick are both the **next** tick — zero same-tick phantom blocking and zero lost hold tick!
   - Clear `want_guard[agent] = -1` for all agents.
6. **`read_wind_ups(mut w, tick)`**:
   - **Pass A (`cock_started`)**: for each live AI with `cock_started[agent]`:
     - Clear `cock_started[agent] = false`.
     - Look up `victim = w.target[agent]`. If `victim >= 0` and `w.cocked[agent] > 0`:
       - Call `thrown = defend_thrown(mut w, tick, tick, victim, agent, w.swing[agent], land = 0, changed = false)`.
       - Record one-throw context (Fix C2!):
         - `w.drawn_foe[agent] = if thrown == Thrown.NotAsked then -1 else victim`
         - `w.drawn_guard[agent] = if thrown == Thrown.TakenUp then i8(w.guard[victim]) else i8(-1)`
   - **Pass B (`swing_started`)**: for each live AI with `swing_started[agent]`:
     - Read & clear `from_cock = w.swing_from_cock[agent]`, `changed = w.swing_changed[agent]`, `w.swing_started[agent] = false`, `w.swing_from_cock[agent] = false`, `w.swing_changed[agent] = false`.
     - If `victim >= 0 and w.wind[agent] > 0`, `land = tick + w.wind[agent]`:
       - If `not from_cock`: `defend_threat(mut w, tick, victim, agent, w.swing[agent], land)`.
       - If `from_cock` (**exact `D-BO75YJHZJRGPGLYU` one-throw parity with `fight.pmr:435-443`!**):
         - `same_foe = (victim == w.drawn_foe[agent])`
         - `took_up = same_foe and (w.drawn_guard[agent] >= 0)`
         - `still_holds = took_up and (w.guard[victim] == int(w.drawn_guard[agent]))`
         - `held_past_guard = int(w.feint_hold[agent]) > brain::guard_hold_ticks_of(w, victim)` (checked before clearing `feint_hold`!)
         - If `same_foe and not took_up and not changed and not held_past_guard`:
           - Defender was already asked at press (`Unread`) and blow is unchanged -> **DO NOTHING!** Zero second roll! (35% stays 35%, never 57.75%!)
         - Else if `still_holds and not changed and not held_past_guard`:
           - `defend_still(mut w, tick, victim, agent, w.swing[agent], land)` (commits existing guard to `land`, zero second roll!).
         - Else if `changed or held_past_guard or (not same_foe) or (took_up and not still_holds)`:
           - `defend_thrown(mut w, tick, tick, victim, agent, w.swing[agent], land, changed = changed and still_holds)` (rolls `reads_change` on real feint switch against a defender holding its read guard, or fresh `reads` otherwise!).
     - Always clear `w.drawn_foe[agent] = -1`, `w.drawn_guard[agent] = -1`, `w.feint_hold[agent] = 0` after release!
   - **Fix H5 inside `take_up`**: set `guard_commit` when `raising_or_swap or cock_to_release or (prev_land < 0)` so a proactive ready guard (`prev_land == -1`, `guard_commit == 0`) that already holds the matching aim upgrades cleanly into a committed reactive guard!
7. Clear `swing_ended`, `world::recount`, swap double buffers (`x/y/vel`), `foresee_stops`, `w.tick += 1`.

---

### 4. Weighted Strikes, Proactive Guard, Riposte, AI Feints & Client Hygiene

1. **Weighted Strike Selection (`melee::pick_weighted`)**:
   - Filter to eligible aims: `offers[aim] >= 0` AND `aim != exclude_aim`.
   - If `eligible_count == 0` (e.g., 1-aim weapon with `exclude_aim`): fall back cleanly to all `offers[aim] >= 0` (never modulo zero!).
   - If `guard >= 0` and `Seeing` draw passes (`< eff_see_steps`), restrict to eligible aims with `not rules.stops(weapon, guard, aim)`; if none remain open, fall back to all eligible aims.
   - Draw in `0..total_weight` using deterministic splitmix64 integer math (`int_weights` precomputed at load time).
2. **Proactive Guard**:
   - Purely drawn from `(brain.aim_weights, Purpose.ProactiveAim)` when unguarded, not winding/cocked/withdrawing, `proactive_requires_shield => unit.shield`, on cadence `(w.tick + agent) % brain.proactive_guard_every_ticks == 0`, inside `[unit.reach, proactive_guard_range_m]` or in reach on cooldown. Never reads other agents' mutable combat state (Fix C5).
3. **Post-Block Riposte (Fix H6)**:
   - Shared `sim::on_block(w, victim, impact_tick)` called from BOTH `sim::resolve` (AI-vs-AI blocks) AND `fight::judge_blows` (player-vs-AI blocks, verifying `owner_at(pending.land, victim) < 0` and subtracting elapsed `w.tick - impact_tick` latency from `riposte_window_ticks`).
   - In `steer`, check `riposte_active = (w.riposte_left[agent] > 0)` BEFORE decrementing `w.riposte_left[agent]` so a 1-tick window is always usable. Suppresses feinting and adds `riposte_see_bonus_steps` (applied once) when striking during the window.
4. **AI Cocking & Feinting + Client Transitions (Fix H8)**:
   - On cock entry in `steer`: drop guard, set `w.cocked = 1`, `w.swing = a0`, `w.feint_hold = H`, `w.cock_started = true`, clear `w.stopped = false`, `w.victim = -1`.
   - While `w.cocked > 0`: validate target alive/in-reach/in-arc/not-over-leash/not-withdrawing; on failure cancel cleanly (`cocked = 0`, `feint_hold = 0`, `drawn_foe = -1`, `drawn_guard = -1`).
   - On release (`w.cocked >= int(w.feint_hold)`): compute `old_aim = w.swing[agent]`, optionally switch (`exclude_aim = old_aim`), set `w.wind = max(wind_up_ticks - held, release_ticks)`, `w.cooldown = unit.cooldown_ticks`, `w.cocked = 0`, `w.swing_started = true`, `w.swing_from_cock = true`, `w.swing_changed = (new_aim != old_aim)` (preserving `w.feint_hold`, `w.drawn_foe`, `w.drawn_guard` until `resolve::read_wind_ups` consumes and clears them!).
   - **`client/served.pmr`**:
     - Add `or state.cocked` to AI `lock_combat` (`served.pmr:1239`).
     - In `fight_of` (`served.pmr:1344-1379`): when transitioning out of `state.cocked`, transfer `motion.drawn` ONLY if `state.wind > 0`; if `state.wind == 0` (cock -> idle or cock -> guard cancellation) or on death/handover, reset `motion.drawn = 0.0`, `motion.floor = 0.0`, `motion.cocked_at = -1.0`.
   - **`core/net/fight.pmr:603`**: guard delayed `judge_strikes` stopped write with `w.wind[strike.attacker] == 0 and w.cocked[strike.attacker] == 0`.
   - **`bench/net/melee_run.pmr:365`**: detect newly started AI swings by tracking per-agent previous wind-up (`prev_wind == 0 and w.wind[agent] > 0`, landing at `w.tick + w.wind[agent]`) so shortened feint releases are captured in telegraph latency metrics.

---

### 5. Threat-Aware Targeting & Zero-Trig Foot Turning

1. **Threat-Aware Targeting (`best_enemy_in`)**:
   - Preserve all existing hard eligibility rules first: slot-centered `normal_range` / `reach_limit` disk, body-centered `is_rear` defense, straggler self-defense, and `withdrawing` drop rules. Keep `nearest_enemy_in` unchanged for `face_at_foe`.
   - Fast path: when all three bonuses (`target_threat_bonus_m`, `target_front_bonus_m`, `target_mounted_bonus_m`) are `0.0`, use pure squared-distance comparison (`0` `sqrt` calls).
   - Scored path: `score = dist - front_bonus - threat_bonus - mounted_bonus` (applied strictly among enemies ALREADY passing the hard eligibility disk/reach filter, so a large `target_mounted_bonus_m` never picks an unreachable rider over an eligible melee foe; committed `threat_attacker` within `unit.reach` takes precedence on immediate self-defense retarget). Exact ties break by grid cell/index order.
2. **Zero-Trig Bounded Foot Turning (`melee::turn_toward`)**:
   - At load time in `BrainProfile`, precompute `(foot_turn_cos_free, foot_turn_sin_free)` and `(foot_turn_cos_guard, foot_turn_sin_guard)` for `max_rad = deg_to_rad(foot_turn_deg_s) / tick_hz` (and scaled by `guard_turn_scale`).
   - At runtime (zero `trig::arctan2`, zero `cosine`, zero `sine`!):
     ```pomar
     let dot = cur_x * want_x + cur_y * want_y
     if dot >= step_cos { return Point(x = want_x, y = want_y) }
     let cross = cur_x * want_y - cur_y * want_x
     let sign  = if cross >= 0.0 then 1.0 else -1.0   // deterministic antipodal tie-break
     let rx    = cur_x * step_cos - cur_y * (sign * step_sin)
     let ry    = cur_x * (sign * step_sin) + cur_y * step_cos
     // renormalize (rx, ry)
     ```
   - Describe accurately as an **AI reaction constraint**: actual flanking vulnerability window is measured empirically (note that a 120° shield cone covers a 180° rear attacker once the defender rotates 120°, not 180° — at `360 deg/s * 0.7 = 252 deg/s` while guarding, `120°` takes `~0.48 s`, roughly one full `450 ms` wind-up!).

---

### 6. Mounted Wind-Up Parity & 2D Cavalry Charge–Pass–Wheel Cycle

#### A. Idempotent Mounted Wind-Up Drive Cap (Fix C4)
- **Single authoritative cap, NEVER multiplicative double-scaling**:
  - Host `sim.pmr` (player & AI mounted wind-up): cap voluntary velocity magnitude to `<= unit.max_speed * w.melee.mounted_swing_drive_share` (`cap_mounted_swing_speed`).
  - Client `client/served.pmr`:
    - `stands()`: returns `served.fighter.winding(served.seen) and (not mounted or served.rules.mounted_swing_drive_share == 0.0)`.
    - `stance()`: populates `winding = fighter.winding(served.seen)` and `mounted_swing_share = served.rules.mounted_swing_drive_share` (update `avatar::AT_EASE` too).
  - Client `client/avatar.pmr` (`field_steer`):
    - When `stance.mounted and stance.winding`, cap normalized drive length to `most = floor(stance.mounted_swing_share * STEER_FULL) / STEER_FULL` (so quantized `i8` steer sent to host AND replayed by `predict::reconcile` is ALREADY `<= mounted_swing_drive_share`, and the host's idempotent cap leaves it completely unaltered across `0.0`, `0.5`, `1.0`, diagonal inputs, partial analog inputs, release, landing, and handover!).

#### B. Mounted Rewind Projection & Telegraph Parity (Fix H7)
- **Foot path untouched** (bit-identical to HEAD for all unmounted blows).
- **Mounted player blows** (`w.units[pending.entry].mounted and w.melee.mounted_swing_drive_share > 0.0`) in `fight::judge_blows`:
  - Require embodiment & historical ownership validity: `pending.striker == avatar`, `pending.release >= at.owned_since`, `history.owner_at(pending.release, avatar) == seat`, `history.owner_at(pending.land, avatar) == seat`.
  - Check history retention: ONLY project if `pending.release >= history.oldest()` and `pending.land >= history.oldest()` (never silently clamp via `base_of`). Otherwise use authoritative `(x_at(land), y_at(land))`.
  - When valid: test `dist((pending.x, pending.y), (x_at(release), y_at(release))) <= judge.trust_m`. If trusted, project `cand = clamp_to_field(pending.x + (x_at(land) - x_at(release)), pending.y + (y_at(land) - y_at(release)))` and accept iff `dist(cand, (x_at(land), y_at(land))) <= judge.trust_m`; else fall back to `(x_at(land), y_at(land))`.
- **Player mounted telegraph parity (`fight::hear`)**: when a mounted player cocks/releases while moving, scan `foe_ahead_led(w, avatar, land)` along the projected mounted impact point so AI defenders in the path of a galloping player lance receive the exact same wind-up read opportunity as against AI cavalry.

#### C. 2D Cavalry Charge–Pass–Wheel State Machine (Fixes H1–H4)
Active ONLY for mounted AI soldiers with `BrainStyle.ShockCavalry` when Formation posture permits (`Posture.Advance`, `Posture.Engaged`, or `Manoeuvre.Brawl`, AND `not formation.held`, `not formation.withdrawing`).

**Persisted per-rider fields**: `charge_phase: u8` (`0=Ride, 1=Charge, 2=BreakOff, 3=Melee`), `charge_timer: u16`, `charge_dir: u8`, `charge_stuck: u8`.

**Complete Transition Table**:

| Current | Trigger / Guard | Next | State Update |
|---|---|---|---|
| Any (`!= Ride`) | `formation.held` OR `formation.withdrawing` OR `posture == March` OR `posture == Hold` | `Ride` | `charge_timer = 0`, `charge_stuck = 0` (active `wind > 0` still finishes cleanly under `mounted_swing_drive_share`) |
| `Ride` | Permitted posture, target alive, `dist in [trigger_min_m, trigger_max_m]`, not `over_leash`, `cooldown <= wind_up_ticks` | `Charge` | `charge_timer = charge.max_charge_ticks`, `charge_stuck = 0`, `charge_dir = face_of(pass_vec)` |
| `Charge` | `swing_ended` (blow completed) | `BreakOff` | `charge_timer = charge.break_off_ticks`, `charge_stuck = 0`, latch exit tangent `charge_dir` |
| `Charge` | `wind == 0` AND (`dot(target - pos, charge_dir) < -overshoot_m` OR `charge_timer == 0`) | `BreakOff` | `charge_timer = charge.break_off_ticks`, `charge_stuck = 0` |
| `Charge` | `wind == 0` AND target dead/lost | `Ride` | `charge_timer = 0`, `charge_stuck = 0` |
| `Charge` | `wind == 0` AND forward speed `< stuck_speed_mps` for `stuck_timeout_ticks` (`charge_stuck >= stuck_timeout_ticks`) | `Melee` | `charge_timer = charge.melee_fallback_ticks`, `charge_stuck = 0` |
| `BreakOff` | `charge_timer == 0` (hard bounded exit!) | `Ride` | `charge_stuck = 0` |
| `BreakOff` | speed `< stuck_speed_mps` for `stuck_timeout_ticks` (pinned during break-off!) | `Melee` | `charge_timer = charge.melee_fallback_ticks`, `charge_stuck = 0` |
| `Melee` | `target < 0` OR `dist >= trigger_min_m` | `Ride` | `charge_timer = 0`, `charge_stuck = 0` |
| `Melee` | `charge_timer == 0` AND `target >= 0` AND `dist < trigger_min_m` | `BreakOff` | `charge_timer = charge.break_off_ticks`, `charge_stuck = 0`, latch peel-out `charge_dir` away from target |

- **First-pass acquisition (Fix H1)**: While `ShockCavalry` is in `Posture.Advance` and within `formation.leash_m` of its slot, `company_target_of` acquires targets within `min(tuning.acquire_range, formation.leash_m + unit.reach + charge.acquire_lead_m)` (e.g., `2.2 + 1.6 + 3.5 = 7.3 m`) polled every `charge.acquire_every_ticks` (e.g., `2` ticks), without ever relaxing the rider's physical displacement leash (`eff_leash`)!
- **2D impact prediction (Fix H2)**: Before initiating lance wind-up in `Charge`, step a lightweight 2D kinematic roll-forward of `Motion.step` (`T = w.melee.wind_up_ticks - 1` ticks — the exact pre-swap tick `falls_on` evaluates!) along `charge_dir * unit.max_speed * mounted_swing_drive_share` against constant-velocity target `(tx + vtx * T * dt, ty + vty * T * dt)`. Start wind-up ONLY if the predicted landing point satisfies BOTH `dist_land <= unit.reach * charge.lead_reach_margin` AND `within_arc` with `charge.lead_arc_margin_deg` safety! Target locking (`falls_on`) is untouched; a missed lead window transitions cleanly into `BreakOff` without wasting cooldown on a guaranteed whiff.
- **Sweeping lateral wheel in `BreakOff` (Fix H4)**: Steer along `charge_dir`, smoothly rotating `charge_dir` by `charge.wheel_turn_deg_s` toward the flank/slot reform point clamped inside `eff_leash` and field bounds. Because `want` rotates smoothly rather than flipping 180°, `Motion.step` maintains gallop momentum through a wide sweeping curve back to attack range!
- **Leash-collapse resilience (Fix H3)**: Because `BreakOff` clamps its reform point to the current tick's `eff_leash` (even if `wrap_active` drops from `14 m` to `6 m` or `2.2 m`) and `charge_timer` guarantees bounded exit back to `Ride`, riders never oscillate or deadlock when all riders separate simultaneously!

---

### 7. Memory, Wire, `world::digest` & Save v20

- **Per-agent persisted state (Save v20, hashed in `world::digest`)**:
  - `riposte_left: Array[u16]` (2 B)
  - `feint_hold: Array[u16]` (2 B)
  - `drawn_foe: Array[int]` (4 B)
  - `drawn_guard: Array[i8]` (1 B)
  - `charge_phase: Array[u8]` (1 B)
  - `charge_timer: Array[u16]` (2 B)
  - `charge_dir: Array[u8]` (1 B)
  - `charge_stuck: Array[u8]` (1 B)
  - **Persisted array payload**: **14 bytes/agent** (~70 KB at 5,000 agents).
- **Per-agent transient steer intents (never saved, reset on every steer path)**:
  - `want_guard: Array[i8]` (1 B), `cock_started: Array[bool]` (1 B), `swing_from_cock: Array[bool]` (1 B), `swing_changed: Array[bool]` (1 B) = **4 bytes/agent** (~20 KB at 5,000 agents).
- **Snapshot wire**: **0 new snapshot fields** (reuses existing `cocked`, `guard`, `wind`, `swing`, `stopped`, `face`; snapshot byte rate will still be measured on `deb15.lan` because more active guards/cocks change delta activity).
- **`world::digest` (Fix H9)**: Hash `troop.brain` per formation plus all 8 persisted per-agent arrays; unit-tested by mutating each field individually and asserting digest inequality.
- **Save v20 (`core/save/header.pmr` `VERSION = 20`, Fix C6)**:
  - Pass `content_changed: bool` from `header::get` into `battle::get_world` on **both** `battle::restore` and `host::restore`.
  - Formation header writes & checks `brain_id` alongside `company_id`.
  - Read `cocked` against `CEILING` first (not new `hold_ticks`), then validate:
    - **Always enforced (structural)**: valid ranges/enums, mutual exclusion (`wind > 0` / `cocked > 0` / `guard >= 0`), `player >= 0` has inactive AI sentinels (`feint_hold == 0`, `drawn_foe == -1`, `drawn_guard == -1`, `riposte_left == 0`, `charge_phase == Ride`, `charge_timer == 0`, `charge_stuck == 0`), fallen agents have inactive sentinels, `guard_commit <= guard_left`, `drawn_guard >= 0 => drawn_foe >= 0`.
    - **Strict on `not content_changed`**: reject timers exceeding current brain/melee limits, reject non-`Ride` `charge_phase` on unmounted/non-charge brains, reject live AI `cocked > 0` without valid enemy `target` or offered `swing` or `cocked <= feint_hold`.
    - **Normalized on `content_changed`**: clamp `guard_left`, `guard_commit`, `riposte_left`, `charge_timer`, `charge_stuck` to restored profile bounds; reset `charge_phase` to `Ride` if restored brain lacks `charge`; cancel any AI cock whose `cocked > new hold_ticks` or `feint_hold == 0` or unoffered `swing` AND clear any defender's `threat_land == 0` referencing that cancelled attacker!

---

## Alternatives Considered

1. **Keep AI judgment keys in `melee.json` as global fallbacks with optional `brains.json` overrides**:
   - *Rejected*: Two sources of truth invite silent-shadow bugs where editing `melee.json` has no effect. Moving the 5 AI judgment keys to `brains.json` makes `melee.json` purely shared physical rules.
2. **Drive cavalry charges by oscillating the Layer 2 formation anchor in `company.pmr`**:
   - *Rejected*: Conflicts with Layer 3 `FlankStage`/`EngageSector` waypoints, jerks banners, and fails when half a squadron is pinned while half rides clear. Per-rider Layer 1 cycling strictly inside Formation directives keeps the hierarchy clean.
3. **Approximate AI feinting without persisted `drawn_foe`/`drawn_guard` one-throw memory**:
   - *Rejected* (caught in Astra review C2): Re-rolling an unread unchanged cock at release violates `D-BO75YJHZJRGPGLYU`, inflating a 35% read chance to ~57.75%. Persisting `(drawn_foe, drawn_guard)` gives exact player–AI parity.
4. **Compute on-foot turning with `trig::arctan2` / `cosine` / `sine` every tick**:
   - *Rejected* (caught in Astra review Medium): 25-term `f64` `arctan2` per foot agent per tick is avoidable hot-path overhead at 5,000 agents; precomputed `(step_cos, step_sin)` 2D rotation needs zero trig at runtime.

---

## Risks & Owner Design Calls

### Key Risks
- **Balance trial drift (`L-5CV3Z6RFD5GP4DI7`)**: Brain policies and cavalry passes will move `content/bench/trials.json` ratios. Mitigation: measure all 6 trials on `deb15.lan` before and after, reporting every number transparently.
- **Performance & bandwidth gates (`content/bench/benches.json`)**: `battle-crush-1t`, `battle-crush-4t`, and `battle-coop-paced-1t` all gate **p99 ≤ 8.0 ms**; proactive guards and feints also increase combat state changes in snapshots. Mitigation: measure exact `p99_ms`, snapshot bandwidth, and melee latency on quiet `deb15.lan`.
- **Cavalry wrap/Engaged interaction under strict Formation leash**: Under strict `eff_leash`, `cavalry_wing`'s `6.0 m` `leash_engage_m` (when `wrap_active` drops) bounds how wide riders wheel. Mitigation: stress-test all-riders-break-off-together in unit tests and `tactical_flank`/`coop` before considering any Layer 2 leash widening.

### Owner Design Calls (Decisions Needed Before `phase: execute`)

1. **Tier judgment dice now vs waiting for `slice/actor-skills`?**
   - **(a) Recommended — Constrained hybrid**: Differentiate fighting style & tactical discipline across roles immediately (proactive shield readiness, riposte window, weapon aim weights, anti-cavalry spear priority, bare-vs-shield stance, cavalry charge cycle, and modest role guard-hold/feint discipline), while avoiding a broad troop-wide `read_chance`/`see_chance` accuracy ladder that duplicates `slice/actor-skills` Model C (and routing all judgment through `SkillMod` applied once).
   - **(b) Strict judgment-dice freeze**: Keep `read_chance = 0.35`, `read_change_chance = 0.60`, `see_chance = 0.35`, `guard_hold_ms = 1200` identical on every troop until `slice/actor-skills` ships; differentiate only role/weapon/tactic behaviors now.
   - **(c) Full tier judgment ladder now**: Differentiate `read_chance`, `see_chance`, `guard_hold_ms`, and `feint_chance` broadly across `rabble -> spearman -> swordsman -> household_guard` immediately (re-measuring `bench:trials`).

2. **Mounted kinetic charge damage bonus?**
   - **(a) Recommended — Movement & charge-pass-wheel cycle only first**: Ship `mounted_swing_drive_share = 1.0` + 2D cavalry charge-pass-wheel without speed-based damage scaling, establishing readable effective cavalry passes before layering a separate damage multiplier.
   - **(b) Add forward-speed lance charge damage bonus now**: Physics-only bonus requiring rider forward speed above threshold (charge-capable weapons only, applied equally to player riders and AI horsemen across `sim::resolve`, `judge_blows`, and `judge_strikes`).

3. **On-foot AI turn-rate cap (`foot_turn_deg_s`)?**
   - **(a) Recommended — Enable smooth bounded foot turning** (zero-trig precomputed step; e.g., `360–450 deg/s` free, `~0.7x` while guarding/cocked) as an AI reaction constraint giving flankers a real measured ~0.45–0.50 s vulnerability window before a defender's 120° shield cone swings around.
   - **(b) Keep instant 1-tick foot facing snap** (`foot_turn_deg_s = 0.0` in shipped brains).

4. **AI cocking & feinting scope?**
   - **(a) Recommended — Full shared-rule AI cocking & feinting** (with exact `D-BO75YJHZJRGPGLYU` one-throw parity via persisted `drawn_foe`/`drawn_guard`, mutual exclusion in `watches`, and clean client cancellation transitions) on skilled duelists (`retainer_sword`, `guard_duelist`, `bare_duelist`).
   - **(b) Defer AI feinting to a follow-up slice** and ship the remaining Layer 1 behaviors first.

5. **Single source of truth for AI judgment keys (`melee.json` vs `brains.json`)?**
   - **(a) Recommended — Move the 5 AI-only judgment keys (`read_chance`, `read_change_chance`, `see_chance`, `guard_hold_ms`, `guard_commit_ms`) out of `melee.json` into `brains.json`** so `melee.json` holds purely shared physical/directional rules.
   - **(b) Keep fallback defaults in `melee.json`** and allow `brains.json` overrides.

6. **Cavalry charge freedom vs Formation discipline?** *(surfaced by Astra review)*
   - **(a) Recommended — Strict Formation envelope**: Riders charge, pass, and wheel strictly inside Layer 2's active Formation leash (`eff_leash`) and only during `Posture.Advance` / `Posture.Engaged` / `Brawl`, obeying `Hold` and `March` strictly. Only revisit Layer 2 leash if evidence shows `cavalry_wing`'s `6.0 m` engage leash is too tight.
   - **(b) Formation-authorized pass envelope**: Add an explicit `leash_charge_pass_m` allowance in `companies.json` (`cavalry_wing`) granting wider pass/wheel room during `Advance`/`Engaged`.
