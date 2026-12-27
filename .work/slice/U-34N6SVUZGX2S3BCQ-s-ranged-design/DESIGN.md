# Design: General Ballistics & Archers (`slice/s-ranged-design`)

## Problem

M3 opens with ranged combat—bows first, then javelins on the same ballistic mechanism—while preserving M0–M2 gates (8 ms p99 sim at 5,000 agents on `deb19`, 3 Mbit/s per-player upload at 20 Hz, `1t == 4t` bit-identical determinism, host-authoritative netcode, forward-moving saves, and typed moddability).

Ranged weapons cut across every layer simultaneously: 3D ballistic flight and swept contact against bodies and shields (including shields at rest), multi-weapon carry and weapon swapping, Model C `archery`/`throwing` skill integration, weapon-driven ranged AI with friendly-fire hold-off and order override, snapshot/wire state for hundreds of simultaneous projectiles plus bounded stuck-missile visuals, and player bow lag compensation. Designing and measuring the hot path up front prevents M3 slices from colliding with the 8 ms tick gate or 3 Mbit/s wire budget.

## Scope & Resolved Owner Calls

From `drive-calls/2026-12-27a-archers/archers.answers.jsonl` (all 9 applied):

- **Order & scope:** Ranged first (`what-is-m3=ranged-first`), bows in the first cut (`first-cut=bows`), javelins next on the same ballistic core, then charge (`B-3G3MYWJ3FFC35SHS`), orders menu (`B-IHOIMSWUL2YMJO5P`), and guard countermeasures (`B-MZWO5AMUL756IGVU`).
- **Two bows in content:** Long bow (`long_bow`) and steppe recurve bow (`steppe_recurve_bow`).
- **Contact geometry regardless of melee decision:** `unless-contact=arrows-touch` — even if `drive-calls/2026-12-26b-contact` had rejected melee contact hits, missiles still hit what they touch, including shields at rest. No guard-table fallback branch exists for missiles.
- **Update from `drive-calls/2026-12-26b-contact/contact.answers.jsonl` (answered `2026-12-27T21:16:57Z`):** The owner answered `touch=yes` (**Branch A — shared contact hits — is adopted**), `starts-inside` blocked (`inside: "counts"`, cramped soldiers use overhead/thrust), `weapon-in-the-way=always` (`clash: "any"`), and `comrades=stop`. (That sheet belongs to `task/contact-hits-trial` and is not marked applied by this slice; both Branch A and Branch B plus the new `inside=counts, clash=any` rule were measured on `deb19.lan` below.)
- **Player bows:** In the first cut (`player-bows=in-cut`, `s-avatar-bow`).
- **Quivers:** Limited in base content (`quiver=limited`), data-driven so mods can set unlimited (`count: 0`).
- **Friendly fire & orders:** Arrows hit whoever they touch; AI archers hold fire into melees containing friends (`friendly-fire=hits-anyone-careful`), unless explicitly ordered to shoot that formation (`ordered-into-melee=order-overrides`).
- **Mounted archers:** Deferred (`mounted-archers=later`), but physics, content schemas, and AI keep the door open cleanly.
- **Skills:** Integrate `archery` (bows) and then `throwing` (javelins) under Model C (`D-NI7THLLXTDZ7TRCR`).
- **Merge gating:** Only `s-ranged-design` executes now beside M2. Permanent code slices (`s-two-weapons` → `s-arrows-fly` → `s-arrows-seen` → `s-archer-troops` → `s-archers-commanded` → `s-avatar-bow` → `s-archer-gates` → `s-archer-playtest`) begin after M2's sim slices (including adopted contact hits) merge. The throwaway probe will be re-run on M2's merged tree before `s-arrows-fly` starts.

---

## Approach

### 1. General Ballistic Flight Physics & Content Schemas

Ballistic flight is completely generic over content (`PILLARS.md`, `D-IXVTAKKSGLMVXCRF`): bows, javelins, crossbows, slings, or modded arcane bolts differ only in JSON parameters.

#### Fixed-Step 3D State & Integrator (`core/battle/ballistics.pmr`, new in `s-arrows-fly`)

Each active missile in `World` holds SoA arrays indexed by slot `0..MISSILES_MOST-1` (`MISSILES_MOST = 4096`):

- `id: u32` (monotonic host-assigned ID starting at 1; `0` = inactive slot),
- `kind: u8` (index into `Content.missiles`),
- `shooter: i32`, `side: u8`, `weapon_slot: u8`, `launch_tick: i32`, `age_ticks: u16`,
- `x, y, z: f32`, `vx, vy, vz: f32` (current 3D position and velocity; `z = 0` is ground),
- `base_damage: f32` (captured at launch from the shooter's active graded weapon so mid-flight swaps, takeovers, or shooter death never alter an airborne missile).

Per tick (`dt = 1.0 / f32(tick_hz)`), symplectic Euler with quadratic aerodynamic drag advances `(P0, V0) → (P1, V1)`:

- `speed = sqrt(vx*vx + vy*vy + vz*vz)`
- `drag = kind.drag_k * speed` (quadratic drag `a_drag = -drag_k * |v| * v`, `drag_k >= 0.0`)
- `vx1 = vx - (vx * drag) * dt`
- `vy1 = vy - (vy * drag) * dt`
- `vz1 = vz - (vz * drag + gravity_mps2) * dt`
- `P1 = P0 + V1 * dt`

Why symplectic Euler with quadratic drag:
- Zero transcendental math (`trig.pmr` is only needed at launch, never in flight).
- Identical pure function runs on host sim and client trajectory prediction (`core/battle/ballistics.pmr`), keeping client rendering bit-aligned with host state.
- **Velocity inheritance:** At launch, `V_launch = V_muzzle + shooter_vel * kind.inherit_velocity_share` (`0.0..1.0`). Setting `inherit_velocity_share = 1.0` naturally carries horse speed when mounted archers arrive later, with zero future physics rewrite.
- **Termination:** A missile terminates on earliest of: (a) contact hit with a solid, (b) ground impact `z1 <= 0.0` at exact `t_ground = z0 / (z0 - z1)`, (c) leaving the battle field `[0, width] × [0, height]`, or (d) `age_ticks >= kind.max_flight_ticks`.
- **Speed-scaled impact damage:** `impact_damage = base_damage * clamp(speed / kind.ref_speed_mps, kind.min_speed_scale, kind.max_speed_scale)` (setting `min = max = 1.0` gives flat damage in mods).

#### Content Schemas (all hashed into `battle.digest`, fail-closed at load)

1. **`content/battle/missiles.json`:**
   - `gravity_mps2` (range `0.1..50.0`, base `9.81`).
   - `missiles[]`: `{ id, radius_m, drag_k, max_flight_s, inherit_velocity_share, ref_speed_mps, min_speed_scale, max_speed_scale, shield_stops, part_multipliers: { head, trunk, arm, leg, horse }, kill_kind }`.
   - Base entries: `bodkin_arrow` (heavier long-bow shaft, lower drag `0.0020`, `radius_m = 0.025`), `steppe_arrow` (lighter recurve shaft, drag `0.0028`, `radius_m = 0.025`), and later `javelin_missile`.
   - `part_multipliers` default to `1.0` across all parts initially; content controls any headshot or mount scaling without code changes.
   - `kill_kind` names an entry in `melee.json#kinds` (or dedicated ranged kill kind added to the shared kill-kind table, kept strictly `<= 16` so `AIM_BITS = 4` holds).

2. **`content/battle/items.json` (extended in `s-two-weapons` / `s-arrows-fly`):**
   - Melee weapons (`slot: "weapon"`) gain optional `"hands": "one" | "two"` (default `"one"`).
   - Ranged weapons (`slot: "ranged"`) specify: `id`, `family` (mapped 1:1 in `skills.json`), `missile` (names `missiles.json`), `hands` (`"one"` | `"two"`), `mounted_allowed: bool`, `damage`, `muzzle_speed_mps`, `draw_s`, `min_draw_s`, `reload_s`, `min_reload_s`, `max_hold_s`, `draw_move_share`, `spread_deg`, `min_spread_deg`, `min_pitch_deg`, `max_pitch_deg`, `release_height_m`, `ammo_source`: `"quiver"` (bows) or `"stack"` with `stack_count` (future javelins, `0` = unlimited).
   - Quivers (`slot: "quiver"`) specify: `id`, `missile` (names `missiles.json`), `count` (`0` = unlimited for mods, `1..65534` finite).
   - **Base bow entries:**
     - `long_bow`: `hands: "two"`, `mounted_allowed: false`, `family: "long_bow"`, `missile: "bodkin_arrow"`, slower draw/nock (`draw_s ~ 1.05`, `reload_s ~ 0.75`), faster flatter shot (`muzzle_speed_mps ~ 58`), higher damage, tighter `min_spread_deg`, paired with `long_quiver` (`count: 24`).
     - `steppe_recurve_bow`: `hands: "two"`, `mounted_allowed: true`, `family: "recurve_bow"`, `missile: "steppe_arrow"`, faster draw/nock (`draw_s ~ 0.75`, `reload_s ~ 0.55`), nimbler `draw_move_share`, slightly lower speed (`~52 m/s`), paired with `steppe_quiver` (`count: 30`).
   - **Fail-closed kit rules (`core/battle/content.pmr`):**
     - A kit holds `1..WEAPON_SLOTS_MOST` (`4`) weapons (melee and/or ranged). At least one melee weapon is required if a troop has no unlimited ammo (or melee fallback is enforced per unit design); duplicate weapon slots are ordered by kit list (`slot 0` = starting active slot).
     - Two-handed weapon + shield in the same kit is allowed ONLY if the kit also carries a one-handed weapon, and the shield is stowed on the back (inactive for melee guard and drawn on the back) while the two-handed weapon is active; alternatively, for clarity in M3's bow cut, foot archers carry bow + quiver + one-handed sidearm (no shield), while future javelin skirmishers carry one-handed javelins + shield + sidearm. Any kit pairing a `hands: "two"` weapon with a `bearer` role fails closed (`D-RFKOGXCGXOYMT6HW`: standard hand cannot draw a two-handed bow or carry a shield).
     - A `mounted` troop equipping a ranged weapon with `mounted_allowed == false` fails closed at load.
     - Every `"ammo_source": "quiver"` weapon requires a quiver in the same kit whose `missile` matches the weapon's `missile` (or compatible class); an unmatched quiver fails closed.

---

### 2. Swept Hit Geometry (Both Remaining `26b-contact` Branches)

Under `unless-contact=arrows-touch`, missiles always intersect the posed 3D solids built from `content/render/bodies.json` + `poses.json` (`core/battle/forms.pmr`).

#### Both Branches After `26b-contact`

- **Branch A (`26b-contact = yes`, ADOPTED):**
  Missiles share `w.forms` (`forms::Forms`) and `w.stands[]` already built for `strikes::strike`. Zero additional `stand` pass and zero duplicate shape tables.
- **Branch B (`26b-contact = no`, historical fallback retained in probe verification):**
  `forms::Forms` loads in **missile-only mode** (`melee_strikes = false`): `bake` constructs `solids`, `balls`, `cores`, `tall_m`, `widest_m`, and `tallest_m` for every unit's posed bodies (rest + guard + combat poses so shields at rest and raised shields match what clients draw), while skipping melee-only `shafts`, `fars`, `arms`, `spans`, and `edges`. In `runner::tick`, `Work.Strike` is skipped, and `Work.Stand` runs only on ticks with `w.missile_count > 0` (paying 0 ms in pure-melee battles; missiles do not use `Stand.was`).

#### Collision Pipeline & Conservative Prefilter Proof (`L-SAG26UYNULBIZRSI`, `L-LNF2X3KW4YE4BRXH`)

Every prefilter bound is precomputed at bake time from the exact baked solids and proven strictly conservative (zero false negatives).

**Minkowski box-corner radius (`box_pad = sqrt(3) * r`):** Because `contact::meets` tests a ray against each OBB expanded on all three local axes by `r` (`(hx + r, hy + r, hz + r)`), the circumsphere of the expanded OBB has radius `sqrt((hx+r)^2 + (hy+r)^2 + (hz+r)^2) <= solid.round + sqrt(3) * r` (up to `~18 mm` larger than `solid.round + r` for `r = 0.025 m`). Every conservative bounding-sphere and height/grid pad therefore uses `box_pad = kind.radius_m * 1.733 + 0.001` (`> sqrt(3) * r`), guaranteeing zero false negatives against `contact::meets` (verified by brute-force oracle: `0 / 12,705` mismatches).

1. **Bake-time bounds added to `forms::Forms` and `forms::Form`:**
   - `form.tall_m = max over all non-Weapon solids of form across all poses of (solid.frame.pos.y + solid.round)`
   - `forms.tallest_m = max over all forms of form.tall_m`
   - `w.max_went_m = max over unit in w.units of (unit.max_speed * w.dt)` (replaces hardcoded `WENT_MOST_M = 0.35`, so modded fast units never outrun the grid pad).
2. **Tick-level vertical cull:** If `min(z0, z1_eff) > table.tallest_m + box_pad`, skip all grid lookup and collision tests for this missile. High-arc volleys spend ~80–90% of flight time above `tallest_m` (~2.0–2.8 m) and cost only ~15 FLOPs/tick.
3. **Ground clamp (with matched target interpolation):** If `z0 > 0.0` and `z1 <= 0.0`, compute `t_end = clamp(z0 / (z0 - z1), 0.0, 1.0)` and clip the missile end to `P1_eff = P0 + (P1 - P0) * t_end` (`t_end = 1.0` otherwise). So plunging arrows cannot hit feet underground after striking dirt AND moving targets remain synchronized over `[0, t_end]`, the target's end position is also interpolated to `Q1_eff = (struck.x - struck.went_x * (1 - t_end), struck.y - struck.went_y * (1 - t_end), 0)`, and any hit fraction `frac` from `contact::meets` scales to tick time `t_hit = frac * t_end`.
4. **2D grid walk (`w.cell_start`, `w.cell_items`, `cell_size = 2.0 m`):**
   Walk the 2D cells overlapping the clipped horizontal segment `(x0, y0) → (x1_eff, y1_eff)` padded by `pad = table.widest_m + w.max_went_m + box_pad`.
   For each live agent `other` in those cells (`other != shooter`; **friends are NOT skipped** per `friendly-fire=hits-anyone-careful`):
   - **Per-form height cull:** Skip if `min(z0, z1_eff) > other_form.tall_m + box_pad`.
   - **Horizontal segment-to-point cull:** Let `struck = &w.stands[other]`, `went = hypot(struck.went_x, struck.went_y)`, `core_r = table.cores[other_form.far_first + struck.pose]` (already proven max over all non-Weapon solids of `ball_reach(solid)` in `forms.pmr`). Skip if squared 2D distance from `(struck.x, struck.y)` to segment `(x0, y0)-(x1_eff, y1_eff)` exceeds `(core_r + went + box_pad)^2`.
5. **Single-segment body-frame transform (no `solid_seen` rotation needed):**
   Because the missile moves linearly from `P0` to `P1_eff` and `struck` moves linearly from `Q0 = (struck.x - struck.went_x, struck.y - struck.went_y, 0)` to `Q1_eff` over `[0, t_end]`, their relative motion is a single straight 3D segment:
   - `R0 = (x0 - Q0.x, y0 - Q0.y, z0)`
   - `R1 = (x1_eff - Q1_eff.x, y1_eff - Q1_eff.y, z1_eff)`
   Transform `R0` and `R1` **once** into `struck`'s body frame (`+x` left, `+y` up, `+z` forward; matching `contact.pmr#seen_by` and `strikes.pmr#Area.of`):
   - `B = (face_y * R.x - face_x * R.y, R.z, face_x * R.x + face_y * R.y)`
   Construct `seg = forms::Shaft(butt = B0, tip = B1, thick = r, thin = r, flat = (0, 0, 0))`.
6. **Per-solid `Ball` cull → exact analytical `contact::meets`:**
   Iterate `nth in 0..(form.stills + form.moveds)`, skipping `Part.Weapon` (bare weapon shafts/crossguards do not intercept arrows). Test 3D point-to-segment distance from `table.balls[idx]` to `(B0, B1)` against `(ball.round + box_pad)^2`, then call `contact::meets(&seg, &table.solids[idx], 0.0, 0.0, 0.0)` directly in `struck`'s frame.
   - `solid.disc == true` handles shields analytically—both raised in guard AND **carried at rest** (`doing.guard == -1` keeps the shield limb in its resting pose in `forms.solids`).
   - **Deterministic earliest-hit tie-break:** Prefer strictly smaller `t_hit = frac * t_end`; on exact `t_hit` equality, `Part.Shield` beats body/horse parts, then smaller `victim` index, then smaller `solid` index `nth`.
7. **Damage & hit resolution (in serial `sim::resolve`):**
   - `Part.Shield` with `kind.shield_stops`: stops the missile (`damage = 0`), emits `LandedEvent(Surface.Shield)`.
   - `Part.Head | Trunk | Arm | Leg | Horse`: multiplies `impact_damage` by `kind.part_multipliers[part]`, applies summed armour via `melee::taken(&w.melee, dmg, victim_unit.armour)` (`D-SPIGKMVSQSTISJ23` holds until per-part armour coverage arrives), emits `LandedEvent(Surface.Body | Surface.Horse)`. On kill (`health <= 0`), runs `world::clear_dead_combat` + `cancel_ai_cocks_on`, sets `kill_blow` to `kind.kill_kind` and `kill_from = melee::face_of(-vx, -vy)`.
   - **Avatars hit by missiles:** Because missiles fly in live host time and hit what they touch (including resting or raised shields), arrows resolve directly against live `w.stands[avatar]` in `sim::resolve` without queuing into melee's `w.at_avatars` guard-delay queue.

---

### 3. Tick Placement, Pool Architecture & `1t == 4t` Determinism

#### Phase Order (`core/battle/runner.pmr`)

```
relieve (serial)
→ march (serial)
→ build_grid (serial)
→ steer (parallel, CHUNK=64)          // writes next_x/y, next_vel_x/y, launch_intent[agent], swap_intent[agent]
→ stand (parallel, CHUNK=64)          // Branch A: always; Branch B: iff w.missile_count > 0
→ strike (parallel, CHUNK=64)         // Branch A only (melee contact sweeps)
→ missile_step (parallel, CHUNK=64)   // iff w.missile_count > 0; reads immutable stands + grid + missiles; writes missile_next[slot] & missile_hit[slot]
→ resolve (serial)                    // melee blows → missile hits (ascending missile_id) → missile launches (ascending agent index) → free-list release → swap commits → recount → buffer swap → tick += 1
```

#### Pool, Free List & Determinism Invariants (`L-E7Y7MYDA5E6ECSCN`)

- **Fixed-capacity slot pool (`MISSILES_MOST = 4096`):** Active slots are stored in parallel SoA arrays; a dense `active_slots: Array[u16]` (length `w.missile_count`, maintained in ascending `slot` order or ascending `id` order during serial `resolve`) lets `Work.MissileStep` dispatch `CHUNK = 64` slices over ONLY the `w.missile_count` live missiles, never scanning empty slots.
- **FIFO free queue (`free_slots` ring):** Initialized `0..MISSILES_MOST-1`. Released slots append to the tail in deterministic ascending `missile_id` order during serial `resolve`. FIFO avoids immediate slot reuse across RTT windows for the wire codec and keeps allocation `O(1)` with zero heap traffic.
- **Pool saturation policy (fail-safe & deterministic):** If `w.missile_count == MISSILES_MOST`, new AI launches wait (keeping ammo intact); player shots still resolve (or evict the oldest AI arrow if ever full, though 4,096 concurrent arrows is >2× a 1,000-archer sustained volley).
- **Zero race conditions & variable-length `Runner.share_out`:** `Work.MissileStep` reads only immutable `w.stands[]`, `w.cell_start`/`w.cell_items`, `w.forms`, and current missile arrays; each worker writes ONLY its own slot's `missile_next_*` and `missile_hit[slot]`. Because `Work.MissileStep` runs over `w.missile_count` (which varies per tick and differs from `w.count`), `runner::Shared` packs `(gen << 24) | (total << 4) | work` into one atomic `phase_desc` and advances `next_ticket` monotonically per generation (`gen << 24` + offset) alongside the existing `pending` `WaitGroup`. Late-waking workers from an earlier pass reject mismatched generations (`ticket_g != desc_g`) without touching `pending`, while the caller still proceeds as soon as the last chunk completes without waiting on sleeping workers (preventing multi-millisecond wake-up tail spikes).
- **Serial commit order:** `sim::resolve` processes hits in ascending `missile_id` order (so two arrows hitting the same victim on the same tick always credit the exact same killer and leave the exact same health regardless of thread count), then admits new launches in ascending `agent` index order.
- **Pure RNG & trig:** All aiming/spread/stagger draws use `melee::draw` (`Purpose` extended with `RangedSpreadYaw`, `RangedSpreadPitch`, `RangedStagger`, `RangedTarget`) and `core/battle/trig.pmr` only—zero shared RNG, zero C `libm` trig.
- **Digest:** Active missile state (`id`, `kind`, `x, y, z`, `vx, vy, vz`, `age_ticks`, `base_damage`) and `next_missile_id` are hashed into `world::digest`, so `1t == 2t == 4t` parity covers every airborne arrow.

---

### 4. Multi-Weapon Carry (`s-two-weapons`) & Takeover/Bearer Invariants

- **`UnitKind` (`core/battle/content.pmr`):** Replaces single `weapon/damage/reach/cooldown_ticks` with `weapons: [WEAPON_SLOTS_MOST]WeaponSlot` (`WEAPON_SLOTS_MOST = 4`) and `weapon_count: u8` (`1..4`). Each `WeaponSlot` tags melee vs ranged stats, hand count, and initial ammo (`0xFFFF` sentinel for unlimited).
- **Per-agent state (`core/battle/world.pmr`):**
  - `active_slot: Array[u8]` (`0..weapon_count-1`)
  - `swap_ticks: Array[u8]` (remaining swap animation/lockout ticks; cannot strike, block, or draw while `> 0`)
  - `ammo_left: Array[u16]` (flat `count * WEAPON_SLOTS_MOST`; 40 KB at 5,000 agents)
  - `draw_ticks: Array[u16]` (for ranged draw progress on living archers; 0 when not drawing)
  - `draw_pitch: Array[i8]` (quantized aim elevation while drawing, for snapshot/pose rendering)
- **Form mapping (`core/battle/forms.pmr`):** `forms.of_entry` widens to `of_entry_slot` (`entry * WEAPON_SLOTS_MOST + slot -> form_index`) so an archer holding a bow uses the bow body/rig and the same soldier swapped to a sword uses the sword body/rig.
- **Invariants:**
  - **Weapon-at-release:** `fight::Pending` records `weapon_slot` alongside `entry`, and active missiles record `base_damage` + `kind` at launch, so mid-swing or mid-flight swaps never corrupt resolution.
  - **Takeover (`D-V5EETXPLO65INUOS`):** Taking over a soldier preserves that soldier's `active_slot` and remaining `ammo_left[]` (never refilling quivers or swapping gear); `fight::on_embody` clears any in-progress draw and sets `owned_since = w.tick`.
  - **Standard pickup (`D-RFKOGXCGXOYMT6HW`):** A soldier picking up a fallen standard switches to the troop's `bearer` unit entry (`active_slot = 0`, one-handed sidearm, no shield, no two-handed bow).
  - **Swap cancels active state:** Initiating a swap drops any held guard, cancels any cocked melee blow or drawn bow (preserving the arrow in the quiver!), and refreshes `effective_cooldown[agent]` and cached skill curves for `(w.person[agent], new_slot)`.

---

### 5. Skills Integration (`archery`, `throwing`) & Weapon-Driven Ranged AI

#### Model C Skills (`core/battle/skills.pmr`, `content/battle/skills.json`)

- Add broad skill `"archery"` (bows cut) and later `"throwing"` (javelins cut).
- Add weapon-family proficiencies `"long_bow"`, `"recurve_bow"` (and later `"javelin"`).
- `skills.json#weapons` enforces 1:1 fail-closed mapping of every melee AND ranged weapon family.
- Model C (`applied_skill = max(broad_skill, 0.0) * rank.factor`, unclamped above 100, exact `1.0` at `neutral_applied = 50.0`, zero float work when `person_index < 0`) modulates **only person contributions**, never equipment base stats (`muzzle_speed_mps`, `drag_k`, `damage`, `quiver.count`):
  1. **Draw & reload cadence:** Applies `cadence_multiplier` to `(draw_ticks, reload_ticks)`, floored at the weapon's physical `(min_draw_ticks, min_reload_ticks)`.
  2. **Aiming dispersion / sway:** Adds an `accuracy` curve section in `skills.json` (`neutral_applied = 50.0 → 1.0`, wider below neutral, hyperbolic diminishing reduction above neutral, unclamped above 100) scaling `spread_deg` down toward the weapon's mechanical floor `min_spread_deg`. Both AI release dispersion and player reticle sway/dispersion read this exact curve (`D-4V36OLH2HLC3LFL4`).
  3. **AI tactical modulation (`brain::SkillMod`):** Extends `SkillMod` with neutral-`1.0` `lead_scale` (moving-target lead accuracy) and `ff_margin_scale` (friendly-fire hold-off tightness).

#### Weapon-Driven Ranged AI (Departure from `D-PQKRP7TP742ZRI5A`)

`D-PQKRP7TP742ZRI5A` originally noted that future ranged troops would extend `BrainStyle` with `Skirmisher` and `Archer`. We intentionally **do not** add ranged variants to `BrainStyle`: doing so couples melee fighting style with ranged carry and causes combinatorial churn (e.g., levy bowmen with cudgels vs retainer archers with swords vs shield-bearing javelin skirmishers vs future mounted horse archers).

Instead:
- `BrainStyle` remains purely the melee/manoeuvre fighting style (`RabbleMob`, `SpearLine`, `SwordShield`, `BareFighter`, `ShockCavalry`).
- `BrainProfile` gains an optional `"ranged": RangedSpec` section in `brains.json` (fail-closed: required iff the troop's kit contains any ranged weapon; forbidden otherwise).
- `RangedSpec` holds: `engage_min_m`, `engage_max_m`, `sidearm_enter_m`, `sidearm_exit_m`, `volley_stagger_s`, `draw_hold_min_ms`, `draw_hold_max_ms`, `lead_accuracy`, `ff_corridor_half_m`, `ff_clearance_height_m`, `muzzle_clear_m`.
- **Behaviour in `sim::steer`:**
  - **Sidearm hysteresis:** If any enemy is within `sidearm_enter_m` (or ammo is 0 and melee slot exists), request swap to melee slot; if wielding melee with ammo > 0 and no enemy within `sidearm_exit_m`, swap back to ranged slot (skipped while formation is ordered `Engage`).
  - **Target selection:** Picks an enemy within `(engage_min_m, engage_max_m)`—preferring the formation's ordered `shoot_target` formation if set, else nearest valid enemy formation—evaluating at `retarget_ticks` cadence.
  - **Ballistic lead & elevation solver:** Estimates flight time `T` with drag correction (`T ≈ R / (v0 * cos θ) * (1 + 0.5 * drag_k * R)`), leads target velocity by `lead_accuracy * SkillMod.lead_scale`, solves low-arc launch pitch via `trig::arctan2` + `sqrt`, applies 1 drag-compensation refinement, and rejects shots outside `[min_pitch_deg, max_pitch_deg]` or range.
  - **Friendly-fire check (`hits-anyone-careful` vs `order-overrides`) & shallow archer shapes:**
    1. *Intra-formation clearance & default archer shapes (found in probe):* Tight multi-rank infantry blocks (`block`, 10 ranks × `1.1 m` spacing) firing low arcs (`~10°` at 105 m) shoot directly into their own front rank's heads (`1.45 + 1.1*tan(10°) = 1.64 m < 1.85 m`). Archer formations therefore default in `content/battle/formations.json` to a shallow, wider-spaced `archer_line` / skirmish shape (2–4 ranks, `rank_spacing >= 2.2–2.4 m`, or staggered half-column ranks).
    2. *Muzzle safety (always on, even under override):* checks immediate `1..2` grid cells in front (`<= muzzle_clear_m`) and verifies trajectory height `z(d) > comrade_tall_m + margin` over front-rank comrades so deep or tightly compressed rear ranks hold fire (or loft over them when range allows) instead of hitting their own rank-mates.
    3. *Line/melee safety (`O(F)` over friendly formations, skippable when `formation.shoot_override == true`):* for each friendly formation whose `OccupiedBox` overlaps the 2D corridor of half-width `ff_corridor_half_m`, evaluates ballistic height `z(s)` at that distance; holds fire if `z(s) < tallest_foot_m + ff_clearance_height_m`.
  - **Draw telegraph & release:** Draws for `effective_draw_ticks + stagger` while exposing `DRAWN_BACK` + quantized pitch in snapshots so targets and players see the volley coming, then writes `launch_intent[agent]` for serial admission in `sim::resolve`.

#### Formation Orders & AI Commander (`s-archers-commanded`)

- Append to `uplink::OrderKind` and `orders::Aim`:
  - `ShootFormation { target: int }` — directs a ranged formation to focus fire on enemy formation `target`, setting `shoot_override = true` (overriding friendly-fire melee hold-off per `ordered-into-melee=order-overrides`).
  - `FireMode { hold_fire: bool }` — toggles `HoldFire` / `FireAtWill` (and clears `shoot_override`).
- AI commander (`ai_assess`, `ai_plan`, `ai`) classifies ranged-primary formations (`Capability.Ranged` derived from kit, not unit IDs), positions them behind the line or on open flanks within `engage_max_m`, holds fire when saving ammo out of range, and issues `FireAtWill` (never recklessly overriding into its own melee unless scripted/ordered).

---

### 6. Snapshot/Wire State, Bounded Landed Display & Budget Proof

#### A. Agent Snapshot Extension (`core/net/agent_code.pmr`, `header_code.pmr`)

- Widen `STANCE_BITS` from `2` to `5` (`STANCE_MOST = 31`):
  - bit 0 (`1`): `DRAWN_BACK` (living: melee cocked OR ranged drawing) / `KILL_KNOWN` (dead)
  - bit 1 (`2`): `BEARS`
  - bits 2..3 (`4, 8`): `WEAPON_SLOT` (`active_slot & 3`, covers `WEAPON_SLOTS_MOST = 4`)
  - bit 4 (`16`): `SWAPPING` (`swap_ticks > 0`)
- When a living agent's active slot is ranged, `swing` carries 4-bit quantized draw pitch (`0..15`, strictly `< AT_YOU = 16`, covering weapon pitch bounds in ~7° steps) and `wind` carries remaining draw/swap ticks (`0..255`). Because both ends share content (`agreed_digest`), the client knows deterministically whether `active_slot` is ranged or melee.
- `header_code::AvatarState` adds `ammo_left: u16` (+2 B) and `slot_flags: u8` (+1 B) so the player's HUD quiver count and active slot stay authoritative across prediction, loss, and reconnect (`AVATAR_BYTES: 24 → 27`, `WORST_BYTES: 71 → 74`).
- **Exact `check_blocks` proof (`core/net/content.pmr`):**
  - `datagram_bytes = 1200`, `PREFIX_BYTES = 6`, `WORST_BYTES = 74`, `tag_worst_bits(65535, 255) = 51`.
  - `room = (1200 - 6 - 74) * 8 - 51 = 8,909` bits.
  - `carried = (128 * 255 * 32) / (16 * 30) = 2,176` → `miss_most = 67,712` → `signed_bits(67712) = 35` bits.
  - `motion = 2*35 + 2*17 + 17 = 121` bits; `melee = 17 + 11 + 9 + 17 + 11 = 65` bits (`signed_bits(31) = 11`).
  - `worst_bits = max(87, 1 + 121 + 1 + 65) = 188` bits/agent.
  - `32 * 188 = 6,016` bits `<= 8,909` bits (**2,893 bits = 90 bits/agent headroom**).
  - Steady-state cost for non-swapping slot-0 soldiers: **0 extra bits** (`dstand == 0`).

#### B. In-Flight Missiles as Snapshot State (`KIND_MISSILES = 10` in `handshake.pmr`)

In-flight missiles are replicated as **state**, never fire-and-forget spawn events, so packet loss, reorder, late join, reconnect, or save resume cannot silently lose airborne arrows.

- Partition the `4096` missile slots into **`128` atomic blocks of `32` slots** (`MISSILE_BLOCK = 32`).
- Each player's `MissileBook` holds fixed `O(1)` state: `acked_tick: [128]int`, `sent_at: [128]int`, `known_empty: [128]bool`, `landed_cursor: u64` (~1.2 KB/player, zero dynamic allocation).
- For each non-empty block (or newly-emptied block where `not known_empty[b]`):
  - `block_idx: u8` (1 B), `active_mask: u32` (4 B), `new_mask: u32` (4 B).
  - A slot `s` is set in `new_mask` iff it is active AND `launch_tick[s] > book.acked_tick[b]` (not yet confirmed by this client).
  - For each set bit in `new_mask`, append its immutable 20-byte launch record: `id: u32`, `kind: u8`, `age_ticks: u16`, `x0, y0, z0: 3×u16` (`1/32 m` XY, `1/64 m` Z), `vx0, vy0, vz0: 3×i16` (`1/64 m/s`), `flags: u8`.
  - **Worst-case single block:** `9 + 32 * 20 = 649` bytes, strictly `<= 1187` bytes available after `PREFIX_BYTES (6) + KIND_MISSILES header (7)` — every block is atomic and always fits one datagram.
  - **Steady-state already-confirmed arrows:** cost **0 bytes** beyond the 1-bit `active_mask` flag (9 B for up to 32 flying arrows!).
  - **Loss recovery & termination:** Client acknowledges received missile block runs in `uplink::Command` (`missile_acks`, same `(tick, first_block, blocks)` run-length format as agent acks, max 16 runs). Any block lost in transit keeps its older `acked_tick[b]`, so `launch_tick > acked_tick[b]` automatically resends its unconfirmed launches on the next snapshot (`sent_at[b] < confirmed`). Any terminated arrow whose landing event was dropped is immediately cleared as soon as its bit clears in `active_mask` (or its slot holds a new `id`).

#### C. Bounded Visual Landed Missiles

- **Host:** Single fixed ring `landed: [1024]LandedEvent` with monotonic `landed_seq: u64` (zero per-client retention, not persisted in saves). Each `LandedEvent` (`17 B` on body/shield, `15 B` on ground) carries `missile_id: u32`, `kind: u8`, `surface: u8`, `victim: 24-bit agent id`, body-local `(bx, by, bz): 3×i16` (or ground `(x, y)`), and impact `(yaw: u8, pitch: i8)`.
- **Delivery:** Best-effort (no retransmission), strictly capped at `LANDED_PER_SNAP_MOST = 64` newest events within `LANDED_TTL_TICKS = 15` (`0.5 s`), packed after active missile blocks inside the same per-player byte cap. Overflow drops the oldest visual landings silently while `active_mask` and agent health snapshots remain authoritative.
- **Client:** Fixed-cap stuck-missile ring (e.g., 1,024 total, max 6 per body/shield) with oldest-eviction and TTL fade. Respects the gore switch (`D-PVTOV3P2MKUUD6FJ`): body/horse stuck visuals are suppressed client-side when gore is off, while shield and ground arrows remain visible.

#### D. Worst-Case Bandwidth & Unreachable-Client Proof (`D-HIF5COZLUTITDA4D`)

- **Hard ceiling per active `in_reach` player:** `missile_budget_bytes_per_snap = 6,000 B` (max 5 datagrams × 1,200 B + 5 × 28 B UDP/IP = `6,140 B/snap` × 20 Hz = **`0.982 Mbit/s` absolute ceiling**). Synchronized 1,000-arrow bursts (`~20 KB`) pace cleanly across 3–4 snapshots (150–200 ms), nearest blocks to the player's avatar first, without dropping state or bursting past the link budget.
- **Sustained heavy volley (1,000 archers at 1 shot / 1.8 s = 556 arrows/s, ~1,260–1,320 airborne):**
  Without RTT resend pacing (`launch_tick > acked_tick[b]` resending unacked launches on every 20 Hz snapshot across a 100 ms RTT for 50 ms loss recovery), measured steady-state missile + landed wire cost is **`0.379–0.382 Mbit/s`** per active seat (`~62.5` launch records including RTT resends + `~21` landed events + active block masks + 28 B UDP/IP headers). Combined with agent snapshots on the busiest melee clash seat (`~2.21 Mbit/s`), total peak upload is **`2.593 Mbit/s <= 3.000 Mbit/s`** (`0.407 Mbit/s` headroom). `MissileBook.sent_at[b]` is already retained if future larger bursts ever want optional RTT resend pacing (which halves launch resends to `~0.25 Mbit/s`).
- **Unreachable client (`not host.in_reach(player)`):**
  - `KIND_MISSILES` and `LandedEvent`s are **skipped completely** (matching `room.pmr#fights_for`): **`0 B/s`** missile/landed traffic.
  - On reconnection (`in_reach` becomes true), `landed_cursor` jumps to `max(landed_cursor, current_seq - LANDED_PER_SNAP_MOST)`, preventing any catch-up flood, while `acked_tick[b] == 0` sends only currently live airborne arrows inside the `6,000 B/snap` cap.
  - Host memory is strictly **`O(1)`** (`~1.2 KB/seat` + single 24 KB global ring) regardless of how long a client stays unreachable.

#### E. Protocol & Uplink Changes

- Bump `handshake::VERSION` (`21 → 22+` per slice changing wire format).
- Widen `uplink::EventKind` tag byte from 2-bit kind + 6-bit aim to **4-bit kind + 4-bit aim/slot**, appending `Swap`, `Draw`, `Loose`, `CancelDraw` at the end of `EventKind`. `Loose` carries `yaw: u8`, `pitch: i8`, `x_steps: u16`, `y_steps: u16`, `draw_ticks: u16`.

---

### 7. Player Bow & Lag Compensation (`s-avatar-bow`)

Consistent with `D-FGZVB444O5T66XOK` and the agreed rule (*"rewind to the tick of the release as the player saw it, and the arrow then flies in host time"*):

1. **Client prediction:** Local draw, movement slowdown (`draw_move_share`), reticle sway (from Model C `archery` skill), pitch+yaw aim, hold, cancel/swap, and immediate local arrow launch on release.
2. **Host validation (`fight::hear`):** Enforces ownership fence (`stamp >= owned_since`), monotonic `stamp >= latest_stamp`, alive, active slot is ranged, `swap_ticks == 0`, `ammo_left > 0`, `stamp >= w.tick - judge.rewind`, draw duration in `[min_draw_ticks, max_hold_ticks]`, cooldown ready, release `(x, y)` within `trust_m` of rewound avatar pos, `yaw` within `trust_steps` of rewound avatar face (clamped by rider torso limit when mounted), `pitch` within weapon bounds.
3. **`[release_tick → w.tick]` handoff against `rewind::History`:**
   - Extend `rewind::History` with `active_slot: u8` and `pose: u16` (+3 B/agent/tick ≈ 555 KB total) so exact rewound `contact::Stand`s (with `went = pos(t) - pos(t-1)`) are reconstructible for every tick in `[w.tick - rewind, w.tick]`.
   - At `release_tick`, the host spawns the validated arrow (consuming 1 ammo) and fast-forwards it tick-by-tick across `[release_tick, w.tick)` against `rewind::History` (using the exact same single-segment `Ball` → `contact::meets` pipeline, ignoring targets already dead at that tick or dead in live `World`).
   - **Hit within rewind window** (point-blank / close range): resolves immediately against live `World` (if victim still alive), emits `LandedEvent` + `fight::Verdict(Hit | Blocked)`, and does not enter live flight.
   - **Still airborne at `w.tick`** (medium / long range): admitted directly into `w.missiles` at its exact `w.tick` position/velocity and flies in live host time thereafter, replicated to all clients in `KIND_MISSILES` and blockable by moving shields.
   - **Cost:** ≤8 seats firing ~1 shot / 1.5 s = ≤5 fast-forwards/sec (< 0.05 ms each).

---

### 8. Save Versioning & Content Digest

- Every slice adding saved state bumps `core/save/header.pmr#VERSION` (`24 → 25+`), refusing old saves with an explicit version reason (`PILLARS.md`).
- `core/save/battle.pmr` persists `active_slot`, `swap_ticks`, `ammo_left`, `draw_ticks`, `draw_pitch`, formation ranged orders (`shoot_target`, `hold_fire`, `shoot_override`), `next_missile_id`, and all active `w.missiles` slots + FIFO free-list order (NOT the visual-only `landed` ring).
- `core/save/host.pmr` (`rewind::put`/`get`, `fight::put`/`get`) persists `active_slot`, `pose`, and pending draw state (`draw_start`), normalizing cleanly under `Under.EditedContent` when content edits shrink slots/quivers.
- `content/battle/missiles.json` and the render contact-shape inputs (`bodies.json`, `poses.json`, `render/units.json`) are hashed into `battle.digest` so host and clients always agree on hit geometry (`agreed_digest`).

---

## Alternatives Considered

1. **Extend `BrainStyle` with `Archer` and `Skirmisher` (as originally anticipated in `D-PQKRP7TP742ZRI5A`) vs. Weapon-driven ranged AI + optional `brains.json#ranged` section:**
   *Lost:* Adding `BrainStyle` variants couples melee behaviour to ranged equipment and breaks down for hybrid skirmishers or future mounted archers. Weapon-driven shooting + optional `ranged` section composes cleanly with any melee `BrainStyle` and any troop kit.
2. **Fire-and-forget "arrow launched" net events vs. Slot-block replicated state (`KIND_MISSILES`):**
   *Lost:* Fire-and-forget events drop arrows silently under packet loss and cannot populate airborne volleys on join, reconnect, or save resume. 32-slot atomic blocks give exact recovery, 0-byte steady-state flight per confirmed arrow, and a hard `649 B` single-block bound.
3. **Spawn player arrow at `w.tick` without stepping `[release_tick → w.tick]` vs. Fast-forward over `[release_tick → w.tick)` against `rewind::History`:**
   *Lost:* Spawning at `w.tick` without fast-forwarding makes point-blank shots at moving targets lag by RTT and miss targets the player clearly hit on screen. Stepping `[release_tick → w.tick)` against `rewind::History` makes close shots feel crisp like melee rewind (`D-FGZVB444O5T66XOK`) while keeping medium/long shots in shared live host time.
4. **Hardcode `WENT_MOST_M = 0.35` or use approximate 2D cylinders for arrows vs. Exact baked `tallest_m`/`form.tall_m`/`cores` + analytical `contact::meets`:**
   *Lost:* Approximate cylinders break `unless-contact=arrows-touch` (especially shields at rest and body gaps), and hardcoded bounds violate `L-SAG26UYNULBIZRSI` and fail on modded fast mounts.

---

## Throwaway Volley + Melee Probe Plan & Pre-Stated Disproving Bounds

Before committing to the architecture, a throwaway probe branched from `contact-hits-cost` (`8846739`) will run on `deb19.lan` (quiet `load1 <= 0.3`, governor `performance`, median of 5 repeats) on **1, 2, and 4 threads**, both headless and serving **8 seats** (7 active `in_reach` seats + 1 unreachable seat).

- **Probe scenario:** 5,000 agents (`4,000` melee combatants clashing in dense formation crush + `1,000` archers firing sustained volleys at 1 shot / 1.8 s ≈ 556 launches/s, sustaining ~1,100–1,800 concurrent airborne missiles hitting bodies and shields at rest/guard, plus 1% packet loss simulation on wire accounting).
- **Modes measured:**
  - **Branch A:** Melee `Strike` (contact hits) + `Stand` + `MissileStep` + `Resolve` + 8-seat serving.
  - **Branch B:** Missile-only shapes (`Stand` + `MissileStep` + `Resolve`, melee `Strike` off) + 8-seat serving.

### Pre-Stated Disproving Bounds (Committed Before Measurement)

Derived strictly from `D-BL4EQ7G7ZG3F3M3I` (8 ms p99 sim gate), `D-HIF5COZLUTITDA4D` (3 Mbit/s per player, 1,200 B datagram), and `L-SAG26UYNULBIZRSI`:

1. **Sim tick p99 (5,000 agents, median of 5 quiet runs on `deb19.lan`):**
   - **Branch A (shared contact hits + 1,000-archer volley):** Disproved if headless or 8-seat served p99 **> 8.0 ms** on **4 threads** or **2 threads** (1t also measured against **8.0 ms**; baseline `contact-hits-cost` 1t is `6.78 ms`, leaving `1.22 ms` headroom).
   - **Branch B (missile-only shapes + 1,000-archer volley):** Disproved if headless or 8-seat served p99 **> 8.0 ms** on **1, 2, or 4 threads**.
2. **Wire upload & unreachable seat (`D-HIF5COZLUTITDA4D`):**
   - Disproved if any active `in_reach` seat exceeds **3.0 Mbit/s** sustained upload (agents + fights + `KIND_MISSILES` + `LandedEvent`s + 28 B UDP/IP headers), OR any framed datagram exceeds **1,200 B**, OR the unreachable seat receives **> 0 B** of missile/landed traffic or grows host memory beyond fixed allocation.
3. **Determinism & zero-false-negative prefilter oracle:**
   - Disproved if `world::digest` differs across **1t, 2t, 4t**, OR if the volley produces **0 shield stops** or **0 body hits**, OR if any missile hit differs from an unculled brute-force solid check over a verification window.

---

## Probe Results (`deb19.lan`)

Executed on `deb19.lan` (`Intel Core i5-7500 @ 3.40 GHz`, 4 physical cores, Debian 6.12, CPU governor `performance`, `load_start = 0.09`; sequential blocks raised 1-minute `loadavg` from the probe itself while repeat-to-repeat p50 spread stayed `< 1%` across all 5 repeats) on top of `contact-hits-cost` (`8846739`), `--skip 120 --ticks 600` (5,000 agents: 4,000 dense `press` melee at `x=148/152` + 1,000 archers in 4 `archer_line` groups of 63×4 at `x=20/280`, ~130 m range, ~1,260–1,319 concurrent airborne arrows; served mode runs 8 seats = 7 active `in_reach` with 1% packet loss + 100 ms RTT ack feedback + 1 unreachable seat).

### 1. Simulation & Host Timings (Median of 5 Repeats, ms)

| Mode & Contact Rule | Threads | Sim p50 | **Sim p99** | 8.0 ms Gate | `stand` p99 | `strike` p99 | `missile` p50/p99 | `resolve` p99 | `missile_snap` (7 seats) p99 | `host_total` p99 (33.3 ms tick) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **Branch A headless** (`consistent` `8846739`) | 1t | 4.281 | **6.275** | **PASS (+1.725)** | 0.145 | 3.476 | 0.137 / 0.184 | 0.229 | — | — |
| **Branch A headless** (`consistent` `8846739`) | 2t | 2.641 | **3.809** | **PASS (+4.191)** | 0.102 | 1.826 | 0.101 / 0.156 | 0.239 | — | — |
| **Branch A headless** (`consistent` `8846739`) | 4t | 1.758 | **2.519** | **PASS (+5.481)** | 0.094 | 1.155 | 0.091 / 0.148 | 0.226 | — | — |
| **Branch A served 8 seats** (`consistent`) | 1t | 4.637 | **6.811** | **PASS (+1.189)** | 0.144 | 3.534 | 0.138 / 0.185 | 0.261 | 0.272 | 13.136 *(agents 6.526)* |
| **Branch A served 8 seats** (`consistent`) | 2t | 2.973 | **4.090** | **PASS (+3.910)** | 0.100 | 1.829 | 0.099 / 0.149 | 0.265 | 0.273 | 10.488 *(agents 6.552)* |
| **Branch A served 8 seats** (`consistent`) | 4t | 2.181 | **2.978** | **PASS (+5.022)** | 0.100 | 1.210 | 0.110 / 0.177 | 0.269 | 0.279 | 9.416 *(agents 6.573)* |
| **Branch A headless** (`26b-contact`: `inside=counts, clash=any`) | 1t | 3.591 | **5.637** | **PASS (+2.363)** | 0.144 | 2.686 | 0.138 / 0.184 | 0.231 | — | — |
| **Branch A headless** (`26b-contact`: `inside=counts, clash=any`) | 2t | 2.252 | **3.259** | **PASS (+4.741)** | 0.099 | 1.386 | 0.100 / 0.149 | 0.234 | — | — |
| **Branch A headless** (`26b-contact`: `inside=counts, clash=any`) | 4t | 1.552 | **2.247** | **PASS (+5.753)** | 0.093 | 0.856 | 0.089 / 0.134 | 0.227 | — | — |
| **Branch A served 8 seats** (`26b-contact`: `inside=counts, clash=any`) | 4t | 2.001 | **2.649** | **PASS (+5.351)** | 0.099 | 0.878 | 0.111 / 0.171 | 0.272 | 0.276 | 9.163 *(agents 6.602)* |
| **Branch B headless** (missile-only shapes) | 1t | 2.422 | **3.292** | **PASS (+4.708)** | 0.139 | 0.000 | 0.136 / 0.185 | 0.223 | — | — |
| **Branch B headless** (missile-only shapes) | 2t | 1.619 | **2.061** | **PASS (+5.939)** | 0.095 | 0.000 | 0.096 / 0.134 | 0.234 | — | — |
| **Branch B headless** (missile-only shapes) | 4t | 1.185 | **1.420** | **PASS (+6.580)** | 0.095 | 0.000 | 0.083 / 0.135 | 0.225 | — | — |
| **Branch B served 8 seats** (missile-only shapes) | 1t | 2.824 | **3.640** | **PASS (+4.360)** | 0.145 | 0.000 | 0.139 / 0.186 | 0.256 | 0.265 | 10.002 *(agents 6.342)* |
| **Branch B served 8 seats** (missile-only shapes) | 2t | 2.006 | **2.433** | **PASS (+5.567)** | 0.096 | 0.000 | 0.098 / 0.135 | 0.257 | 0.267 | 8.820 *(agents 6.333)* |
| **Branch B served 8 seats** (missile-only shapes) | 4t | 1.587 | **2.056** | **PASS (+5.944)** | 0.098 | 0.000 | 0.087 / 0.149 | 0.264 | 0.275 | 8.479 *(agents 6.374)* |

*(Note: in served runs, `sim_tick` matches `bench/battle/seated.pmr` and `core/net/serve.pmr#sim_ns` (`admit + advance + judge + fight_encode`) against the 8.0 ms sim gate; `agent_snap` and `missile_snap` report 7-seat 20 Hz snapshot encoding separately, and `host_total` sums all host work against the 33.3 ms tick period.)*

### 2. Wire, Determinism & Brute-Force Oracle Verification

| Check | Pre-Stated Bound | Measured (`deb19.lan`) | Verdict |
|---|---|---|---|
| Peak active-seat upload (Branch A `consistent`) | `<= 3.000 Mbit/s` | **`2.593 Mbit/s`** (agents `2.210`, fight `0.002`, missiles **`0.381`**) | **PASS** |
| Peak active-seat upload (Branch A `26b-contact`) | `<= 3.000 Mbit/s` | **`2.545 Mbit/s`** (missiles `0.381`) | **PASS** |
| Peak active-seat upload (Branch B) | `<= 3.000 Mbit/s` | **`2.344 Mbit/s`** (missiles `0.379`) | **PASS** |
| Max framed datagram length | `<= 1,200 B` | **`1,200 B`** across every seat & mode | **PASS** |
| Unreachable seat (seat 7) missile/landed traffic & state | `0 B`, `O(1)` memory | **`0 B`** (`0.000 Mbit/s`); `1,160 B/seat` book + `24,576 B` global ring | **PASS** |
| `1t == 2t == 4t` bit-identical `world::digest` | Identical across 1t/2t/4t | Branch A headless `0x24f300fd4607f2c8`, served `0xffecbacbaa28f3f9`; `26b-contact` headless `0x983e6621fb209c4d`; Branch B headless `0xd66451699db9e189`, served `0x9cd2d9cba0e1fc14` (15/15 repeats each) | **PASS** |
| Unculled brute-force solid oracle (`deb19.lan`) | `0` mismatches | **`checked = 12,705`, `mismatches = 0`** | **PASS** |
| Non-zero shield stops (incl. at rest) & body hits | `> 0` both | Branch A headless: `launched=10,127`, `avg_active=1,263.5`, `max_active=1,313`, **`shield_stops=578 (at_rest=331)`**, **`body_hits=3,611`**, `ground_hits=4,688`, `kills=85` | **PASS** |

**Key takeaway:** Ballistic simulation (`missile` `0.09–0.18 ms` p99, `resolve` delta `< 0.05 ms`) and 7-seat `KIND_MISSILES` encoding (`0.27 ms` p99 total, `0.38 Mbit/s`/seat) are an order of magnitude smaller than the existing melee and agent-snapshot costs. Every pre-stated disproving bound passed—including **1-thread Branch A served** (`6.811 ms <= 8.0 ms`) and the owner's adopted `26b-contact` rule (`2.649 ms` 4t served, `5.637 ms` 1t headless).

---

## Risks & Open Questions

- **M2 merge baseline drift:** The probe runs on `contact-hits-cost` (`8846739`) before M2's open sim slices merge; re-running the probe on M2's merged `main` is a mandatory gate before `s-arrows-fly` begins.
- **1-thread headroom under Branch A:** On `contact-hits-cost` (`8846739`), Branch A + volley fits inside `8.0 ms` even on 1 thread (`6.275 ms` headless, `6.811 ms` 8-seat served; `5.637 ms` headless under the owner's `inside=counts, clash=any` rule), and has `> 5.0 ms` headroom on 4 threads (`2.519 ms` headless, `2.978 ms` served). Re-measuring after M2's remaining sim slices merge remains mandatory before `s-arrows-fly`.
- **Multi-weapon visual poses (`s-arrows-seen`):** Bow draw/aim rigs and quiver meshes in `content/render/` are owner-judged art/look calls deferred to `s-arrows-seen` / `s-archer-playtest`.
- **Per-part armour coverage:** Summed armour (`D-SPIGKMVSQSTISJ23`) remains in force for arrows until a future gear-coverage slice lands.
