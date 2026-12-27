# Design: General Ballistics & Archers (`slice/s-ranged-design`)

## Problem

M3 opens with ranged combat—bows first, then javelins on the same ballistic mechanism—while preserving M0–M2 gates (8 ms p99 sim at 5,000 agents on `deb19`, 3 Mbit/s per-player upload at 20 Hz, `1t == 4t` bit-identical determinism, host-authoritative netcode, forward-moving saves, and typed moddability).

Ranged weapons cut across every layer simultaneously: 3D ballistic flight and swept contact against bodies and shields (including shields at rest), multi-weapon carry and weapon swapping across captain/bearer transitions, Model C `archery`/`throwing` skill integration, weapon-driven ranged AI with friendly-fire hold-off and order override, replicated snapshot/wire state for hundreds of simultaneous projectiles under a shared per-seat bandwidth scheduler plus bounded stuck-missile visuals, and player bow lag compensation against exact historical stands. Designing and measuring the hot path up front prevents M3 slices from colliding with the 8 ms tick gate or 3 Mbit/s wire budget.

## Scope & Resolved Owner Calls

From `drive-calls/2026-12-27a-archers/archers.answers.jsonl` (all 9 applied):

- **Order & scope:** Ranged first (`what-is-m3=ranged-first`), bows in the first cut (`first-cut=bows`), javelins next on the same ballistic core, then charge (`B-3G3MYWJ3FFC35SHS`), orders menu (`B-IHOIMSWUL2YMJO5P`), and guard countermeasures (`B-MZWO5AMUL756IGVU`).
- **Two bows in content:** Long bow (`long_bow`) and steppe recurve bow (`steppe_recurve_bow`).
- **Contact geometry regardless of melee decision:** `unless-contact=arrows-touch` — even if `drive-calls/2026-12-26b-contact` had rejected melee contact hits, missiles still hit what they touch, including shields at rest. No guard-table fallback branch exists for missiles.
- **Update from `drive-calls/2026-12-26b-contact/contact.answers.jsonl` (answered `2026-12-27T21:16:57Z`):** The owner answered `touch=yes` (**Branch A — shared contact hits — is adopted**), `starts-inside` blocked (`inside: "counts"`, cramped soldiers use overhead/thrust), `weapon-in-the-way=always` (`clash: "any"`), and `comrades=stop`. (That sheet belongs to `task/contact-hits-trial` and is not marked applied by this slice; the probe measures `inside=counts, clash=any`, baseline `consistent`, and Branch B on `deb19.lan`, while cramped-condition attack selection remains owned by `task/contact-hits-trial`.)
- **Player bows:** In the first cut (`player-bows=in-cut`, `s-avatar-bow`).
- **Quivers:** Limited in base content (`quiver=limited`), data-driven so mods can set unlimited (`count: 0`).
- **Friendly fire & orders:** Arrows hit whoever they touch; AI archers hold fire into melees containing friends (`friendly-fire=hits-anyone-careful`), unless explicitly ordered to shoot that formation (`ordered-into-melee=order-overrides`).
- **Mounted archers:** Deferred (`mounted-archers=later`), while mounted **targets** already exist and are covered by flight geometry, schemas, and M3 oracle gates.
- **Skills:** Integrate `archery` (bows) and then `throwing` (javelins) under Model C (`D-NI7THLLXTDZ7TRCR`).
- **Merge gating:** Only `s-ranged-design` executes now beside M2. Permanent code slices (`s-two-weapons` → `s-arrows-fly` → `s-arrows-seen` → `s-archer-troops` → `s-archers-commanded` → `s-avatar-bow` → `s-archer-gates` → `s-archer-playtest`) begin after M2's sim slices (including adopted contact hits) merge. The throwaway probe will be re-run on M2's merged tree before `s-arrows-fly` starts.

---

## Approach

### 1. General Ballistic Flight Physics & Content Schemas

Ballistic flight is completely generic over content (`PILLARS.md`, `D-IXVTAKKSGLMVXCRF`): bows, javelins, crossbows, slings, or modded arcane bolts differ only in JSON parameters.

#### Fixed-Step 3D State & Integrator (`core/battle/ballistics.pmr`, new in `s-arrows-fly`)

Each active missile in `World` holds SoA arrays indexed by slot `0..MISSILES_MOST-1` (`MISSILES_MOST = 4096`):

- **Identity & replication metadata (immutable after admission):**
  - `id: u32` (monotonic host-assigned ID starting at `1`; `0` = inactive slot; wrap policy skips `0` and skips any currently active ID),
  - `published_rev: u32` (monotonic host publication revision starting at `1`, distinct from physical `release_tick`; assigned when a missile enters `w.missiles`, so rewound player releases and tick-0 launches always exceed any earlier block acknowledgement),
  - `kind: u8` (index into `Content.missiles`, `0..254`),
  - `shooter: i32`, `side: u8`, `weapon_slot: u8`, `release_tick: i32`,
  - `base_damage: f32` (captured at launch from the shooter's active graded weapon so mid-flight swaps, takeovers, or shooter death never alter an airborne missile),
  - **Canonical quantized launch state (immutable, retained for wire retransmission and save/resume):** `qx0, qy0, qz0: u16` (`1/32 m` XY, `1/64 m` Z) and `qvx0, qvy0, qvz0: i16` (`1/64 m/s`), `flags: u8` (bit 0 = player-launched, remaining bits reserved zero).
- **Live flight state (mutated each tick):**
  - `age_ticks: u16`,
  - `x, y, z: f32`, `vx, vy, vz: f32` (current 3D position and velocity; `z = 0` is ground).

**Canonical quantized initial state:** At launch, the host quantizes the physical launch position and velocity into `(qx0..qvz0)` and initializes `(x, y, z, vx, vy, vz)` directly from those exact dequantized `f32` values (`qx0 / 32.0`, `qz0 / 64.0`, `qvx0 / 64.0`, etc.; `<= 3.1 cm` XY, `<= 1.6 cm` Z, `<= 1.6 cm/s` velocity). Because both the host simulation and client visual prediction start from the exact same `f32` initial vector and execute the exact same pure `ballistics::step`, client-rendered flight paths stay bit-identical to host trajectories across arbitrary flight durations without accumulating quantization drift.

Per tick (`dt = 1.0 / f32(tick_hz)`), symplectic Euler with quadratic aerodynamic drag advances `(P0, V0) → (P1, V1)`:

- `speed = sqrt(vx*vx + vy*vy + vz*vz)`
- `drag = kind.drag_k * speed` (quadratic drag `a_drag = -drag_k * |v| * v`, `drag_k >= 0.0`)
- `vx1 = vx - (vx * drag) * dt`
- `vy1 = vy - (vy * drag) * dt`
- `vz1 = vz - (vz * drag + gravity_mps2) * dt`
- `P1 = P0 + V1 * dt`

Why symplectic Euler with quadratic drag:
- Zero transcendental math (`core/battle/trig.pmr` is only needed at launch, never in flight).
- Identical pure function runs on host sim and client prediction (`core/battle/ballistics.pmr`).
- **Velocity inheritance:** At launch, `V_launch = V_muzzle + shooter_vel * kind.inherit_velocity_share` (`0.0..1.0`). Setting `inherit_velocity_share = 1.0` naturally carries horse speed when mounted archers arrive later, with zero future physics rewrite.
- **Termination:** A missile terminates on earliest of: (a) solid contact hit at `t_hit <= t_end`, (b) ground impact or battlefield exit (`has_exit`, see §2), or (c) `age_ticks >= kind.max_flight_ticks` after an unobstructed airborne step.
- **Speed-scaled impact damage:** `impact_damage = base_damage * clamp(speed / kind.ref_speed_mps, kind.min_speed_scale, kind.max_speed_scale)` (setting `min = max = 1.0` gives flat damage in mods).

#### Content Schemas & Fail-Closed Bounds (all hashed into `battle.digest`)

1. **`content/battle/missiles.json`:**
   - `gravity_mps2 ∈ [0.1, 50.0]` (base `9.81`).
   - `missiles[]`: `1..=255` entries (`kind: u8`, `255` reserved/invalid):
     - `id: Str` (unique),
     - `radius_m ∈ (0.0, 0.5]`,
     - `drag_k ∈ [0.0, 1.0]`,
     - `max_flight_s ∈ [0.1, 15.0]` with `max_flight_ticks = ceil(max_flight_s * tick_hz)` strictly in `1..=65534` (`u16`; `15 s = 450` ticks at 30 Hz, bounding client catch-up work),
     - `inherit_velocity_share ∈ [0.0, 1.0]`,
     - `ref_speed_mps ∈ (0.1, 511.0]`, `0.0 <= min_speed_scale <= max_speed_scale <= 10.0`,
     - `shield_stops: bool`,
     - `part_multipliers: { head, trunk, arm, leg, horse }`, each `∈ [0.0, 10.0]` (base `1.0` across all parts initially),
     - `kill_kind: Str` naming an entry in `melee.json#kinds` (total kill kinds strictly `<= 16` so `AIM_BITS = 4` holds).
   - Base entries: `bodkin_arrow` (heavier long-bow shaft, drag `0.0020`, `radius_m = 0.025`), `steppe_arrow` (lighter recurve shaft, drag `0.0028`, `radius_m = 0.025`), and later `javelin_missile`.

2. **`content/battle/items.json` (extended in `s-two-weapons` / `s-arrows-fly`):**
   - Melee weapons (`slot: "weapon"`) gain optional `"hands": "one" | "two"` (default `"one"`).
   - Shared swap duration (`tuning.json#weapon_swap_s ∈ [0.05, 5.0]` → `1 <= swap_ticks <= 255`).
   - Ranged weapons (`slot: "ranged"`) specify:
     - `id`, `family` (mapped 1:1 in `skills.json`), `missile` (names `missiles.json`), `hands` (`"one"` | `"two"`), `mounted_allowed: bool`,
     - `damage ∈ [0.0, 10000.0]`, `muzzle_speed_mps ∈ [1.0, 500.0]`,
     - `0.0 < min_draw_s <= draw_s <= max_hold_s <= 15.0` → `1 <= min_draw_ticks <= draw_ticks <= max_hold_ticks <= 65534`, with base `draw_ticks <= 255` (`core/net/content.pmr#fit`),
     - `0.0 < min_reload_s <= reload_s <= 15.0` → `1 <= min_reload_ticks <= reload_ticks <= 65534`,
     - `draw_move_share ∈ [0.0, 1.0]`,
     - `0.0 <= min_spread_deg <= spread_deg <= 45.0`,
     - `-85.0 <= min_pitch_deg < max_pitch_deg <= 85.0` (avoids vertical gimbal singularity),
     - `release_height_m ∈ [0.2, 4.0]`,
     - `ammo_source`: `"quiver"` (bows) or `"stack"` with `stack_count ∈ 0..=65534` (`0` = unlimited).
   - Quivers (`slot: "quiver"`): `id`, `missile` (names `missiles.json`), `count ∈ 0..=65534` (`0` = unlimited; weapons referencing an unlimited quiver or `stack_count == 0` allocate no finite ammo pool and store `ammo_pool = -1`; `AvatarState.ammo_left = 0xFFFF` is strictly a wire HUD sentinel when the active slot is ranged with `ammo_pool < 0`).
   - **Base bow entries:**
     - `long_bow`: `hands: "two"`, `mounted_allowed: false`, `family: "long_bow"`, `missile: "bodkin_arrow"`, slower draw/nock (`draw_s ~ 1.05`, `reload_s ~ 0.75`), faster flatter shot (`muzzle_speed_mps ~ 58`), higher damage, tighter `min_spread_deg`, paired with `long_quiver` (`count: 24`).
     - `steppe_recurve_bow`: `hands: "two"`, `mounted_allowed: true`, `family: "recurve_bow"`, `missile: "steppe_arrow"`, faster draw/nock (`draw_s ~ 0.75`, `reload_s ~ 0.55`), nimbler `draw_move_share`, slightly lower speed (`~52 m/s`), paired with `steppe_quiver` (`count: 30`).

3. **Cross-document numerical & wire bounds (fail-closed at load in `core/battle/content.pmr` & `core/net/content.pmr#fit`):**
   - **Drag stability (prevents velocity reversal):** For every `(ranged_weapon, unit)` pairing, let `v_max_launch = weapon.muzzle_speed_mps + max_unit_speed * kind.inherit_velocity_share + 0.03` (adding `0.03 m/s > sqrt(3)/64 m/s` to cover worst-case 3D canonical velocity quantization rounding), `v_terminal = if kind.drag_k > 0.0 then sqrt(gravity_mps2 / kind.drag_k) else v_max_launch + gravity_mps2 * kind.max_flight_s`, and `v_bound = max(v_max_launch, v_terminal)`. Fail closed unless `kind.drag_k * v_bound * dt <= 0.5` (ensuring `1 - drag_k * |v| * dt >= 0.5 > 0` on every step) AND `v_max_launch <= 511.0 m/s` (fits `i16` `1/64 m/s` wire velocity `[-512.0, +511.984]`).
   - **Wire launch-coordinate bounds:** When a battle loads ranged weapons, fail closed unless scenario `width <= 2047.0 m`, `height <= 2047.0 m` (fits `u16` `1/32 m` XY `0..2047.968 m`), and max `release_height_m <= 1023.0 m` (fits `u16` `1/64 m` Z `0..1023.984 m`).
   - **Definitively settled kit rules (no deferred alternatives):**
     1. Every unit entry carries `1..=WEAPON_SLOTS_MOST (4)` weapons (`slot 0` = starting active slot).
     2. Any unit entry carrying a finite-ammo ranged weapon (`count > 0` / `stack_count > 0`) MUST also carry at least one melee weapon (`slot: "weapon"`); ranged-only kits are permitted only when every ranged weapon in the kit has unlimited ammo (`0`).
     3. **No two-handed + shield in M3:** A kit combining any `hands: "two"` weapon with a shield (`slot: "shield"`) fails closed at load (foot archers carry bow + quiver + 1h sidearm; future 1h javelin skirmishers carry javelins + shield + 1h sidearm).
     4. **Bearer kit (`D-RFKOGXCGXOYMT6HW`):** A troop's `bearer` kit MUST carry no shield, no `hands: "two"` weapon, and (in M3's bow cut) a single 1h melee weapon (`slot 0`).
     5. **Mounted kit:** A `mounted` troop equipping a ranged weapon with `mounted_allowed == false` fails closed at load.
     6. **Quiver matching, single unlimited representation & shared ammo pools:** Every `"ammo_source": "quiver"` weapon requires a quiver in the same kit matching its `missile` ID (fail closed if missing or unused). **Single internal representation:** ALL melee weapons AND ALL unlimited ranged weapons (`quiver.count == 0` or `stack_count == 0`) store `slot.ammo_pool = -1` and allocate NO finite pool entry. ONLY finite ranged weapons (`quiver.count > 0` or `stack_count > 0`) allocate a finite pool index `ammo_pool ∈ 0..AMMO_POOLS_MOST-1` with `ammo_pool_cap[p] ∈ 1..=65534`. Two finite `"quiver"` weapons sharing a finite quiver map to the same `ammo_pool` index (never duplicating ammo); each finite `"stack"` weapon owns its own `ammo_pool` index (`AMMO_POOLS_MOST = 4`).
     7. **Troop captain/set slot & pool parity:** Within each troop, `captain` and every set in `sets[]` MUST have identical `weapon_count`, identical per-slot role (`is_ranged`), identical finite-vs-unlimited pool assignment (`slot.ammo_pool` index matching 1:1, including `-1` for melee/unlimited), and identical finite pool key `(ammo_source, missile_id, stack_ordinal)` per finite pool index `p`. Captain and ranker sets may still differ in armour, cloak/crest, weapon quality/grade, melee weapon skin, or finite pool capacity `ammo_pool_cap[p]` (clamped on transition, never refilled).

---

### 2. Swept Hit Geometry (Both Remaining `26b-contact` Branches)

Under `unless-contact=arrows-touch`, missiles always intersect the posed 3D solids built from `content/render/bodies.json` + `poses.json` (`core/battle/forms.pmr`). Because `contact::meets` is currently private inside `core/battle/contact.pmr`, `s-arrows-fly` exposes a dedicated public `contact::meets_segment` wrapper sharing the exact same expanded-OBB and finite-disc intersection test (note: `contact::meets` tests expanded boxes and finite discs rather than exact rounded-box Minkowski surfaces; missile precision is defined relative to that shared rule, retaining degenerate-segment `P0 == P1` tests and conservative floating-point margins).

#### Both Branches After `26b-contact`

- **Branch A (`26b-contact = yes`, ADOPTED):**
  Missiles share `w.forms` (`forms::Forms`) and `w.stands[]` already built for `strikes::strike`. Zero additional `stand` pass and zero duplicate shape tables.
- **Branch B (`26b-contact = no`, historical fallback retained in probe verification):**
  `forms::Forms` loads in **missile-only mode** (`melee_strikes = false`): `bake` constructs `solids`, `balls`, `cores`, `tall_m`, `widest_m`, and `tallest_m` for every unit's posed bodies (rest + guard + combat poses so shields at rest and raised shields match what clients draw), while skipping melee-only `shafts`, `fars`, `arms`, `spans`, and `edges`. In `runner::tick`, `Work.Strike` is skipped, and `Work.Stand` runs only on ticks with `w.missile_count > 0` (paying 0 ms in pure-melee battles; missiles do not use `Stand.was`).

#### Collision Pipeline & Conservative Prefilter Proof (`L-SAG26UYNULBIZRSI`, `L-LNF2X3KW4YE4BRXH`)

Every prefilter bound is precomputed at bake time from the exact baked solids and proven strictly conservative against `contact::meets_segment` (zero false negatives).

**Minkowski box-corner radius (`box_pad = sqrt(3) * r`):** Because `contact::meets` expands each OBB along all three local axes by `r` (`(hx + r, hy + r, hz + r)`), the expanded OBB circumsphere radius is `sqrt((hx+r)^2 + (hy+r)^2 + (hz+r)^2) <= solid.round + sqrt(3) * r` (which also covers finite-disc expansion). Every conservative bounding-sphere, height, and grid pad uses `box_pad = kind.radius_m * 1.733 + 0.001` (`> sqrt(3) * r`), guaranteeing zero false negatives against `contact::meets_segment`.

1. **Bake-time bounds added to `forms::Forms` and `forms::Form`:**
   - `form.tall_m = max over all non-Weapon solids of form across all poses of (solid.frame.pos.y + solid.round)`
   - `forms.tallest_m = max over all forms of form.tall_m`
   - `w.max_went_m = max over unit in w.units of (unit.max_speed * w.dt)` (replaces hardcoded `WENT_MOST_M = 0.35`, so modded fast units never outrun the grid pad).
2. **Ground AND field-exit clamp (with synchronized target interpolation & explicit airborne advancement):**
   - Ground exit: `exits_ground = (z1 <= 0.0)`; if `exits_ground`, `t_ground = if z0 <= 0.0 then 0.0 else clamp(z0 / (z0 - z1), 0.0, 1.0)`, else `t_ground = 2.0`.
   - Battlefield boundary exit: `exits_oob = (x0 < 0.0 or x0 > width or y0 < 0.0 or y0 > height or x1 < 0.0 or x1 > width or y1 < 0.0 or y1 > height)`; if `exits_oob`, compute exact 2D slab exit fraction `t_oob ∈ [0.0, 1.0]` of `(x0, y0) → (x1, y1)` against `[0, width] × [0, height]` (`0.0` if starting outside), else `t_oob = 2.0`.
   - Let **`has_exit = exits_ground or exits_oob`** and **`t_end = if has_exit then clamp(min(t_ground, t_oob), 0.0, 1.0) else 1.0`**. Clip the missile end to `P1_eff = P0 + (P1 - P0) * t_end`, and interpolate every candidate target's end position identically over `[0, t_end]` to `Q1_eff = (struck.x - struck.went_x * (1.0 - t_end), struck.y - struck.went_y * (1.0 - t_end), 0.0)`. Any hit fraction `frac ∈ [0.0, 1.0]` from `contact::meets_segment` scales to tick time `t_hit = frac * t_end` (`t_hit <= t_end`).
   - **Mutually exclusive step outcome precedence:**
     1. **Solid contact (`t_hit <= t_end`):** Resolves the earliest solid hit (explicitly settling exact boundary equality `t_hit == t_end` in favor of solid contact over ground/OOB exit) and terminates the missile (§2 step 7).
     2. **Else if `has_exit`:** If `exits_ground and (not exits_oob or t_ground <= t_oob)`, record `LandedEvent(Surface.Ground)` at `P1_eff` and terminate; otherwise terminate silently as `OutOfBounds` (no floating off-map stuck arrows).
     3. **Else (ordinary unobstructed airborne step, `not has_exit`):** Advance live state `(P, V) ← (P1, V1)`, increment `age_ticks += 1`, and terminate silently (no `LandedEvent`) iff `age_ticks >= kind.max_flight_ticks`.
3. **Tick-level vertical cull:** If `min(z0, z1_eff) > table.tallest_m + box_pad`, skip all grid lookup and collision tests for this missile. High-arc volleys spend ~80–90% of flight above `tallest_m` (~2.0–2.8 m).
4. **2D grid walk (`w.cell_start`, `w.cell_items`, `cell_size = 2.0 m`):**
   Walk the 2D cells overlapping the clipped horizontal segment `(x0, y0) → (x1_eff, y1_eff)` padded by `pad = table.widest_m + w.max_went_m + box_pad`.
   For each live agent `other` in those cells (`other != shooter`; **friends are NOT skipped** per `friendly-fire=hits-anyone-careful`):
   - **Per-form height cull:** Skip if `min(z0, z1_eff) > other_form.tall_m + box_pad`.
   - **Horizontal segment-to-point cull:** Let `struck = &w.stands[other]`, `went = hypot(struck.went_x, struck.went_y)`, `core_r = table.cores[other_form.far_first + struck.pose]`. Skip if squared 2D distance from `(struck.x, struck.y)` to segment `(x0, y0)-(x1_eff, y1_eff)` exceeds `(core_r + went + box_pad)^2`.
5. **Single-segment body-frame transform (no `solid_seen` rotation needed):**
   Because the missile moves linearly from `P0` to `P1_eff` and `struck` moves linearly from `Q0 = (struck.x - struck.went_x, struck.y - struck.went_y, 0)` to `Q1_eff` over `[0, t_end]`, their relative motion is one straight 3D segment:
   - `R0 = (x0 - Q0.x, y0 - Q0.y, z0)`, `R1 = (x1_eff - Q1_eff.x, y1_eff - Q1_eff.y, z1_eff)`.
   Transform `R0` and `R1` **once** into `struck`'s body frame (`+x` left, `+y` up, `+z` forward; matching `contact.pmr#seen_by` and inverting `strikes.pmr#Area.of`):
   - `B = (face_y * R.x - face_x * R.y, R.z, face_x * R.x + face_y * R.y)`
   Construct `seg = forms::Shaft(butt = B0, tip = B1, thick = r, thin = r, flat = (0, 0, 0))`.
6. **Per-solid `Ball` cull → exact analytical `contact::meets_segment`:**
   Iterate `nth in 0..(form.stills + form.moveds)`:
   - Skip `Part.Weapon` (explicit missile rule, distinct from melee's `clash=any` rule: bare weapon shafts do not intercept arrows).
   - Skip `Part.Shield` **iff `not kind.shield_stops`** (so a shield-piercing modded missile never lets a non-stopping shield shadow a body hit behind it).
   - Test 3D point-to-segment distance from `table.balls[idx]` to `(B0, B1)` against `(ball.round + box_pad)^2`, then call `contact::meets_segment(&seg, &table.solids[idx])` directly in `struck`'s frame.
   - `solid.disc == true` handles shields analytically—both raised in guard AND **carried at rest** (`doing.guard == -1` keeps the shield limb in its resting pose in `forms.solids`).
   - **Deterministic earliest-hit tie-break:** Prefer strictly smaller `t_hit = frac * t_end`; on exact `t_hit` equality, `Part.Shield` beats body/horse parts, then smaller `victim` index, then smaller `solid` index `nth`.
7. **Damage & hit resolution (in serial `sim::resolve`):**
   - `Part.Shield` (reached only when `kind.shield_stops == true`): stops the missile (`damage = 0`), emits `LandedEvent(Surface.Shield)`.
   - `Part.Head | Trunk | Arm | Leg | Horse`: multiplies `impact_damage` by `kind.part_multipliers[part]`, applies summed armour via `melee::taken(&w.melee, dmg, victim_unit.armour)` (`D-SPIGKMVSQSTISJ23` holds until per-part armour coverage arrives), emits `LandedEvent(Surface.Body | Surface.Horse)`. On kill (`health <= 0`), runs `world::clear_dead_combat` + `cancel_ai_cocks_on`, sets `kill_blow` to `kind.kill_kind` and `kill_from = melee::face_of(-vx, -vy)`.
   - **Avatars hit by missiles:** Arrows fly in live host time and hit what they touch (including resting or raised shields), so they resolve directly against live `w.stands[avatar]` in `sim::resolve` without queuing into melee's `w.at_avatars` guard-delay queue.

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

#### Pool, Free List & Deterministic Saturation (`L-E7Y7MYDA5E6ECSCN`)

- **Fixed-capacity slot pool (`MISSILES_MOST = 4096`):** Engineering capacity sizing (>2× a 1,000-archer sustained volley; not claimed as an upper bound for arbitrary modded fire rates). A dense `active_slots: Array[u16]` (length `w.missile_count`, maintained in ascending `slot` order during serial `resolve`) lets `Work.MissileStep` dispatch `CHUNK = 64` slices over ONLY the `w.missile_count` live missiles.
- **FIFO free queue (`free_slots` ring):** Initialized `0..MISSILES_MOST-1`. Released slots append to the tail in deterministic ascending `missile_id` order during serial `resolve`, avoiding immediate slot reuse across RTT windows and keeping allocation `O(1)` with zero heap traffic.
- **Single deterministic saturation policy (no eviction):** Reserve `PLAYER_SLOTS_RESERVED = 64` slots (`8 × SEATS_MOST`) inside `MISSILES_MOST = 4096`.
  - AI launches allocate only when `w.missile_count < MISSILES_MOST - PLAYER_SLOTS_RESERVED` (`4,032`); if at the AI ceiling, the AI defers launch without spending ammo and retries on the next tick.
  - Player launches allocate up to `MISSILES_MOST` (`4,096`), so AI saturation cannot starve player shots. If all `4,096` slots are simultaneously full (e.g., pathological modded fire rate with 8 players), a player `Loose` deterministically rejects with `Fate.Rejected` and spends **0 ammo** (see §7).
  - `next_missile_id: u32` starts at `1`; if it ever wraps past `0xFFFFFFFF` (`> 49` days at 1,000 arrows/s), it skips `0` and advances past any active ID in the pool before admission.
- **Variable-length `Runner.share_out` — Generation-Checked CAS Protocol (`std/thread.pmr#AtomicInt.compare_exchange`):**
  `Work.MissileStep` dispatches over `total = w.missile_count`, which varies per tick and differs from `w.count`. Because `std/thread.pmr` provides native 64-bit `AtomicInt.compare_exchange(expected, value) -> bool`, `runner::Shared` eliminates the fetch-add/descriptor race with a generation-checked CAS claim loop:
  - **Bit layout (strictly 63-bit non-negative signed 64-bit `int`; bit 63 always `0`, avoiding signed arithmetic-shift hazards):**
    - `phase_desc: AtomicInt` = `(gen << 24) | (total << 4) | work`: `gen` = 39-bit monotonic phase generation (`1 .. (1<<39)-1`, `> 145` years at 120 phases/s; if ever reaching `(1<<39)-1`, quiesce/join workers before resetting `gen = 1`), `total` = 20-bit count (`0..1,048,575`, covering `AGENTS_MOST = 100,000` and `MISSILES_MOST = 4,096`), `work` = 4-bit `Work` enum (`0..15`).
    - `ticket: AtomicInt` = `(gen << 24) | next_first`: `next_first` = 24-bit unsigned offset (`0..16,777,215`).
    - `pending: WaitGroup` = remaining chunk count for the active generation.
  - **Caller publication (`share_out(runner, work, total)`):**
    1. If `total == 0`, return immediately (zero wakes, zero atomics).
    2. Increment caller-owned `runner.gen += 1`; compute `chunks = (total + CHUNK - 1) / CHUNK`.
    3. `shared.pending.add(chunks)` **BEFORE** any ticket of `gen` is published (`ticket` still holds `(gen - 1) << 24 | exhausted`).
    4. `shared.phase_desc.store((gen << 24) | (total << 4) | int(work))` **BEFORE** opening `ticket`.
    5. `shared.ticket.store(gen << 24)` — atomically opens claiming for `gen` at `first = 0`.
    6. Send non-blocking wakes (`if wake.len() == 0 { wake.send(1) }`), run `run_pieces(w, shared)` on caller thread, then `shared.pending.wait()`.
  - **Worker / caller claim loop (`run_pieces`):**
    1. `cur = shared.ticket.load()`; extract `t_gen = cur >> 24`, `first = cur & 0xFFFFFF`. If `t_gen == 0`, return.
    2. `desc = shared.phase_desc.load()`; extract `d_gen = desc >> 24`. If `d_gen != t_gen`, **retry (`continue`) without modifying `ticket` or `pending`**.
    3. Extract `total = (desc >> 4) & 0xFFFFF`. If `first >= total`, return (all chunks claimed).
    4. Attempt `shared.ticket.compare_exchange(cur, (t_gen << 24) | (first + CHUNK))`. If CAS fails (another thread claimed it OR a new generation overwrote `ticket`), **retry (`continue`) without consuming any valid chunk**.
    5. On CAS success, this thread exclusively owns `[first, min(first + CHUNK, total))` of `t_gen`. Because `pending.add(chunks)` happened-before `phase_desc.store` happened-before `ticket.store` happened-before this CAS, `pending` cannot reach `0`—and therefore the caller cannot leave `pending.wait()` or begin `gen + 1`—until this thread finishes `dispatch(desc & 0xF, w, first, last)` and calls `shared.pending.done()`.
  - **Mandatory verification in `s-arrows-fly`:** Dedicated runner unit test injecting deliberate worker delays across alternating empty (`0`), tiny (`1..64`), and full (`5,000`) phases to verify both liveness (no lost tickets / deadlocks) and `1t == 2t == 4t` digest parity, plus explicit audit of Pomar compiler/runtime `AtomicInt` (`rt_atomic_*`) memory-ordering guarantees (acquire/release or seq_cst ordering on `pending`, `phase_desc`, and `ticket`).
- **Serial commit order & pure RNG:** `sim::resolve` commits missile hits in ascending `missile_id` order, then admits new AI launches in ascending `agent` index order. All aiming/spread/stagger draws use `melee::draw` (`Purpose` extended with `RangedSpreadYaw`, `RangedSpreadPitch`, `RangedStagger`, `RangedTarget`) and `core/battle/trig.pmr` only.
- **Complete `world::digest` coverage:** Hash ALL behavior-affecting ranged state into `world::digest`: every active missile (`id`, `published_rev`, `kind`, `shooter`, `side`, `weapon_slot`, `release_tick`, `age_ticks`, canonical `(qx0..qvz0)`, live `(x..vz)`, `base_damage`, `flags`), pool allocation state (`next_missile_id`, `missile_rev`, `missile_rev_wraps`, `free_head`, `free_tail`, live `free_slots` queue order, `block_change_rev`), per-agent carry/draw state (`active_slot`, `swap_ticks`, `ammo_pool_left`, `draw_ticks`, `draw_pitch`), and formation ranged orders (`shoot_target`, `hold_fire`, `shoot_override`).

---

### 4. Multi-Weapon Carry (`s-two-weapons`), Shared Ammo Pools & Captain/Bearer Transitions

- **`UnitKind` (`core/battle/content.pmr`):** Replaces single `weapon/damage/reach/cooldown_ticks` with `weapons: [WEAPON_SLOTS_MOST]WeaponSlot` (`WEAPON_SLOTS_MOST = 4`), `weapon_count: u8` (`1..4`), `ammo_pool_cap: [AMMO_POOLS_MOST]u16` (`AMMO_POOLS_MOST = 4`; **`1..=65534` = finite pool capacity, `0` = unused slot; unlimited ranged weapons allocate NO pool**), and `ammo_pool_key: [AMMO_POOLS_MOST]AmmoPoolKey` (`{ ammo_source, missile_id, stack_ordinal }`, used for captain/set parity checks and `Under.EditedContent` pool remapping). Each `WeaponSlot` holds melee or ranged stats, hand count, and `ammo_pool: i8` (**`-1` for ALL melee AND unlimited ranged weapons**; `0..AMMO_POOLS_MOST-1` strictly for finite ranged weapons). Two finite `"quiver"` weapons matching the same finite quiver share the same `ammo_pool` index and never duplicate ammo; each finite `"stack"` weapon owns its own pool index.
- **Unified ammo helpers (used everywhere — AI `sim::steer`, player `fight::hear`, snapshots, and save normalization):**
  - `has_ammo(w, agent, slot) := (slot.ammo_pool < 0) or (w.ammo_pool_left[agent * AMMO_POOLS_MOST + slot.ammo_pool] > 0)`
  - `spend_ammo(w, agent, slot)`: if `slot.ammo_pool >= 0`, decrements `w.ammo_pool_left[agent * AMMO_POOLS_MOST + slot.ammo_pool]` by `1`; no-op when `slot.ammo_pool < 0`.
  - `hud_ammo_left(w, agent, slot) -> u16`: returns `0xFFFF` if `slot.is_ranged and slot.ammo_pool < 0` (wire HUD sentinel only), `0` if `not slot.is_ranged`, else `w.ammo_pool_left[agent * AMMO_POOLS_MOST + slot.ammo_pool]` (`<= 65534`, never colliding with `0xFFFF`).
- **Per-agent state (`core/battle/world.pmr`):**
  - `active_slot: Array[u8]` (`0..weapon_count-1`)
  - `swap_ticks: Array[u8]` (`0..255`; cannot strike, block, or draw while `> 0`)
  - `ammo_pool_left: Array[u16]` (flat `count * AMMO_POOLS_MOST`; 40 KB at 5,000 agents; unused entries remain `0`)
  - `draw_ticks: Array[u16]` (`0` when not drawing)
  - `draw_pitch: Array[u8]` (quantized aim pitch bucket `0..15` while drawing)
- **Form mapping (`core/battle/forms.pmr`):** `forms.of_entry` widens to `of_entry_slot` (`entry * WEAPON_SLOTS_MOST + slot -> form_index`) so an archer holding a bow uses the bow body/rig and swapped to a sidearm uses the sidearm body/rig.
- **Captain-entry replacement rule retained & exact transition table (`world.pmr#arm`, `L-THJVU2UYSQ3XTF2T`):**
  We **retain** the existing captain-entry model (`world::arm` assigns `troop.captain` while `w.player[agent] >= 0`, `troop.bearer` while `bears`, else `troop.entry_of(agent)`; `core/save/battle.pmr` reconstructs `w.kind[agent]` from the same rule; `client/served.pmr` resolves `Member.{avatar, bearer, standing}` identically). Because §1 Rule 7 enforces identical `weapon_count`, per-slot `is_ranged`, `ammo_pool` index (`-1` vs `0..3`), and finite pool keys across a troop's `captain` and every set in `sets[]`, every entry transition is exact and fail-safe:
  1. **Ranker ↔ Captain (`hand_over` taking a ranker, `release` returning a ranker):** `w.kind[agent]` transitions `drawn ↔ troop.captain`. `active_slot[agent]` is preserved 1:1. Finite vs. unlimited status is identical by §1 Rule 7, and each finite pool `ammo_pool_left[agent, p]` is preserved and clamped to `min(current, new_entry.ammo_pool_cap[p])` (never refilling spent arrows on takeover or release). `clear_combat` + `fight::on_embody` cancel any active draw, swap, cock, wind-up, or guard (0 ammo spent) and refresh skill curves for `(w.person[agent], new_entry, active_slot)`.
  2. **Ranker → Bearer (`raise_standards` standard pickup):** `w.kind[agent]` becomes `troop.bearer`. `active_slot[agent]` resets to `0` (bearer's 1h melee weapon), transient combat/draw/swap state clears, and existing `ammo_pool_left` stays dormant under the soldier's underlying ranker entry `troop.entry_of(agent)` (neither spent nor refilled while carrying the standard; edited-save normalization in §8 validates dormant bearer pools against `troop.entry_of(agent)`, never `troop.bearer`).
  3. **Bearer → Captain (`hand_over` taking over a standing bearer):** `hand_over` clears `bears`, sets `w.kind[agent] = troop.captain`, and `raise_standards` immediately hands the standard to another standing non-player soldier (`world.pmr:625–639`). `active_slot[agent]` resets to `0` (captain's default slot) and dormant finite `ammo_pool_left[agent, p]` (whose pool keys match `captain` by §1 Rule 7) clamps to `min(current, captain.ammo_pool_cap[p])` (so a ranker who already fired arrows before picking up the standard does not regain spent ammo when taken over).
  4. **Living → Fallen:** Fallen agents retain their final `w.kind[agent]`, `active_slot[agent]`, and `bears` bit so corpses render with the weapon/standard they fell holding.
  5. **Weapon-at-release & swap cancellation:** `fight::Pending` records `weapon_slot` alongside `entry`, and active missiles capture `base_damage` + `kind` at launch. Initiating a swap drops any held guard, cancels any cocked blow or drawn bow (preserving the arrow in its pool), and refreshes `effective_cooldown` / ranged cadence caches for `(w.person[agent], new_slot)`.
- **Client resolution contract (`client/served.pmr`):** `Member` retains `{standing, bearer, avatar}` and indexes render body kinds by `(entry_role, active_slot)` using `active_slot` directly from the snapshot's `stance` byte at that historical tick.

---

### 5. Skills Integration (`archery`, `throwing`) & Weapon-Driven Ranged AI

#### Model C Skills (`core/battle/skills.pmr`, `content/battle/skills.json`)

- Add broad skill `"archery"` (bows cut) and later `"throwing"` (javelins cut).
- Add weapon-family proficiencies `"long_bow"`, `"recurve_bow"` (and later `"javelin"`).
- Generalize `skills.pmr:173–195` (currently melee-indexed against `melee_rules.weapons`) to a unified weapon-family mapping table covering every melee AND ranged weapon family 1:1 fail-closed.
- Model C (`applied_skill = max(broad_skill, 0.0) * rank.factor`, unclamped above 100, exact `1.0` at `neutral_applied = 50.0`, zero float work when `person_index < 0`, `D-NI7THLLXTDZ7TRCR`) modulates **only person contributions**, never equipment base stats (`muzzle_speed_mps`, `drag_k`, `damage`, `quiver.count`):
  1. **Draw & reload cadence (`skills::resolve_ranged_cadence`):** Applies `cadence_multiplier` to `(draw_ticks, reload_ticks)`, floored at the weapon's physical `(min_draw_ticks, min_reload_ticks)`. Used identically by AI archers and host-authoritative player `Loose` validation (`D-4V36OLH2HLC3LFL4`).
  2. **Aiming dispersion / sway:** Adds an `accuracy` curve section in `skills.json` (`neutral_applied = 50.0 → 1.0`, wider below neutral, hyperbolic diminishing reduction above neutral, unclamped above 100) scaling `spread_deg` down toward `min_spread_deg` for both AI release dispersion and player reticle sway.
  3. **AI tactical modulation (`brain::SkillMod`):** Extends `SkillMod` with neutral-`1.0` `lead_scale` and `ff_margin_scale`.

#### Weapon-Driven Ranged AI (Replacing Future `BrainStyle` Consequence of `D-PQKRP7TP742ZRI5A`)

`D-PQKRP7TP742ZRI5A` noted in its consequences that future ranged troops would extend `BrainStyle` with `Skirmisher` and `Archer`. We keep `D-PQKRP7TP742ZRI5A`'s melee-profile decision intact while explicitly replacing that future consequence: extending `BrainStyle` couples melee fighting style with ranged carry and causes combinatorial churn across levy bowmen, retainer archers, shielded skirmishers, and future mounted archers.

Instead:
- `BrainStyle` remains purely the melee/manoeuvre style (`RabbleMob`, `SpearLine`, `SwordShield`, `BareFighter`, `ShockCavalry`).
- `BrainProfile` gains an optional `"ranged": RangedSpec` section in `brains.json` (fail-closed: required iff the troop's kit contains any ranged weapon; forbidden otherwise).
- `RangedSpec` holds: `engage_min_m`, `engage_max_m`, `sidearm_enter_m`, `sidearm_exit_m`, `volley_stagger_s`, `draw_hold_min_ms`, `draw_hold_max_ms`, `lead_accuracy`, `ff_corridor_half_m`, `ff_clearance_height_m`, `muzzle_clear_m`.
- **Behaviour in `sim::steer`:**
  - **Sidearm hysteresis:** If any enemy is within `sidearm_enter_m` (or `not has_ammo(w, agent, active_slot)` and a melee slot exists), request swap to melee slot; if wielding melee with a ranged slot satisfying `has_ammo(w, agent, ranged_slot)` and no enemy within `sidearm_exit_m`, swap back to ranged slot (skipped while formation is ordered `Engage`).
  - **Target selection:** Picks an enemy within `(engage_min_m, engage_max_m)`—preferring the formation's ordered `shoot_target` formation if set, else nearest valid enemy formation—evaluating at `retarget_ticks` cadence.
  - **Ballistic lead & elevation solver:** Estimates flight time with drag correction (`T ≈ R / (v0 * cos θ) * (1 + 0.5 * drag_k * R)`), leads target velocity by `lead_accuracy * SkillMod.lead_scale`, solves low-arc launch pitch via `trig::arctan2` + `sqrt`, applies 1 drag-compensation refinement, and rejects shots outside `[min_pitch_deg, max_pitch_deg]` or range.
  - **Friendly-fire restraint (`hits-anyone-careful` vs `order-overrides`) & shallow archer shapes:**
    1. *Default archer shapes (`content/battle/formations.json`):* Tight 10-rank infantry blocks (`block`, `1.1 m` rank spacing) firing low arcs shoot into their own front rank's heads (`1.45 + 1.1·tan 10° = 1.64 m < 1.85 m`). Archer formations default to a shallow, wider-spaced `archer_line` / skirmish shape (2–4 ranks, `rank_spacing >= 2.2–2.4 m`).
    2. *Muzzle safety (always on, even under override):* checks immediate `1..2` grid cells ahead (`<= muzzle_clear_m`) and requires trajectory height `z(d) > comrade_tall_m + margin` over front-rank comrades so compressed rear ranks hold fire rather than shooting their own rank-mates.
    3. *Line/melee safety (`O(F)` over friendly formations, skipped ONLY when `formation.shoot_override == true` AND the archer's actual selected target belongs to `formation.shoot_target`):* for each friendly formation whose `OccupiedBox` overlaps the 2D corridor of half-width `ff_corridor_half_m`, evaluates `z(s)` at that distance and holds fire if `z(s) < tallest_foot_m + ff_clearance_height_m`.
    4. **Override binding & auto-expiry invariant:** `formation.shoot_override` authorizes bypassing line/melee friendly-fire restraint strictly for shots aimed at `formation.shoot_target` itself. If `formation.shoot_target` is alive but temporarily out of range and an archer falls back to another target formation, the fallback shot MUST still pass full line/melee friendly-fire checks (never inheriting `shoot_override`). Whenever `shoot_target` is eliminated (`alive == 0`), invalid, or replaced by any non-`ShootFormation` order (e.g. `FireMode`, `Hold`, `March`, `Engage`), `shoot_override` clears to `false` immediately.
  - **Draw telegraph & release:** Draws for `effective_draw_ticks + stagger` while exposing `DRAWN_BACK` + quantized pitch in snapshots, then writes `launch_intent[agent]` for serial admission in `sim::resolve`.

#### Formation Orders & AI Commander (`s-archers-commanded`)

- Append to `uplink::OrderKind` (8-byte simple orders) and `orders::Aim`:
  - `ShootFormation { target: int }` — focuses fire on enemy formation `target` and sets `shoot_override = true` for that target (`ordered-into-melee=order-overrides`).
  - `FireMode { hold_fire: bool }` — toggles `HoldFire` / `FireAtWill` and clears `shoot_override = false`.
- AI commander (`ai_assess`, `ai_plan`, `ai`) derives `Capability.Ranged` from kit (never unit IDs), positions ranged formations behind the line or on open flanks within `engage_max_m`, holds fire out of range, and issues `FireAtWill` (never recklessly overriding into friendly melee unless explicitly ordered).

---

### 6. Snapshot/Wire State, Bounded Landed Display & Shared Bandwidth Proof

#### A. Agent Snapshot Extension & Ranged-Aware Decode (`core/net/agent_code.pmr`, `header_code.pmr`, `snapshot.pmr`)

- Widen `STANCE_BITS` from `2` to `5` (`STANCE_MOST = 31`):
  - bit 0 (`1`): `DRAWN_BACK` (living: melee cocked OR ranged drawing) / `KILL_KNOWN` (dead)
  - bit 1 (`2`): `BEARS`
  - bits 2..3 (`4, 8`): `WEAPON_SLOT` (`active_slot & 3`, covers `WEAPON_SLOTS_MOST = 4`)
  - bit 4 (`16`): `SWAPPING` (`swap_ticks > 0`)
- **Ranged-aware decode in `snapshot::held` (eliminates collision with `STOPPED = 8` / `AT_YOU = 16` in `snapshot.pmr:794–796`):**
  1. **Dead (`state.health == 0`):** `swing = 0`, `stopped = false`, `at_you = false`, `pitch = 0`, `swapping = false`, `slot = (stance >> 2) & 3`, `bears = (stance & BEARS) != 0`, `kill = if (stance & KILL_KNOWN) != 0 then some(Kill(state.swing, state.face)) else none`.
  2. **Alive & swapping (`(stance & SWAPPING) != 0`):** `swapping = true`, `wind = state.wind` (remaining swap ticks, `<= 255`), `cocked = false`, `swing = 0`, `stopped = false`, `at_you = false`, `pitch = 0`, `guard = -1`.
  3. **Alive & not swapping:** Determine `is_ranged = client.slot_is_ranged(agent, bears = (stance & BEARS) != 0, slot = (stance >> 2) & 3)`. Because §1 Rule 7 guarantees `captain` and every set in `sets[]` have identical `is_ranged` per slot and `bears` is carried in the exact same `stance` byte of that historical tick, `is_ranged` is unambiguous at every historical tick without tracking historical player ownership:
     - **If `is_ranged`:** `pitch = state.swing & 15` (`0..15`, linearly mapping `[min_pitch_deg, max_pitch_deg]`, NEVER masked by `STOPPED = 8` or `AT_YOU = 16`), `swing = 0`, `stopped = false`, `at_you = false`, `cocked = (stance & DRAWN_BACK) != 0`, `wind = state.wind` (remaining draw ticks; encoder saturates `min(remaining_ticks, 255)` while sim holds `u16`, and `core/net/content.pmr#fit` enforces base `draw_ticks <= 255` and `swap_ticks <= 255`).
     - **If melee (`not is_ranged`):** Existing melee decode unchanged (`swing = state.swing % STOPPED`, `stopped = (state.swing & STOPPED) != 0`, `at_you = state.swing >= AT_YOU`, `pitch = 0`).
- `header_code::AvatarState` adds `ammo_left: u16` (+2 B, encoded via `hud_ammo_left`: finite pool count `0..=65534`, `0xFFFF` wire HUD sentinel when active slot is ranged with `ammo_pool < 0`, `0` when melee) and `slot_flags: u8` (+1 B: active slot + swapping/drawing flags) so HUD quiver count stays authoritative (`AVATAR_BYTES: 24 → 27`, `WORST_BYTES: 71 → 74`).
- **Exact `check_blocks` proof (`core/net/content.pmr`):**
  - `datagram_bytes = 1200`, `PREFIX_BYTES = 6`, `WORST_BYTES = 74`, `tag_worst_bits(65535, 255) = 51`.
  - `room = (1200 - 6 - 74) * 8 - 51 = 8,909` bits.
  - `carried = (128 * 255 * 32) / (16 * 30) = 2,176` → `miss_most = 67,712` → `signed_bits(67712) = 35` bits.
  - `motion = 2*35 + 2*17 + 17 = 121` bits; `melee = 17 + 11 + 9 + 17 + 11 = 65` bits (`signed_bits(31) = 11`).
  - `worst_bits = max(87, 1 + 121 + 1 + 65) = 188` bits/agent.
  - `32 * 188 = 6,016` bits `<= 8,909` bits (**2,893 bits = 90 bits/agent headroom**).
  - Unchanged slot-0 delta frames cost **0 extra bits** (`dstand == 0`); whole snapshots add 3 bits only on agents with non-zero `face` or `stance`.

#### B. In-Flight Missiles as Snapshot State (`KIND_MISSILES = 10` in `handshake.pmr`)

In-flight missiles are replicated as **state**, never fire-and-forget spawn events, using a `(rev_epoch: u16, published_rev: u32)` revision pair completely decoupled from physical `release_tick`:
- `w.missile_rev: u32` lives in `World` (deterministic, starts at `0`, bumped `+1` on every missile admission or removal; `0` is the unacked/empty sentinel).
- **Revision wrap (`w.missile_rev >= 0xFFFF0000`):** During serial `sim::resolve`, reset `w.missile_rev = 1`, re-stamp every active missile's `published_rev = 1`, set `w.block_change_rev[b] = 1` for non-empty blocks (and `0` for empty blocks), and increment deterministic `w.missile_rev_wraps: u32 += 1`.
- **Host session epoch (`host.missile_epoch: u16`, `1..=65535`, `0` reserved):** Initialized to `1` on fresh server start and persisted in `core/save/host.pmr` (validated `1..=65535` on load). Define modular increment `next_epoch(e) = if e == 65535 then 1 else e + 1`. On **every save restore** (exact or edited), the host advances strictly from the live connected session's epoch using modular ordering (never numeric `max`): let `base_epoch = if live_host_epoch != 0 then live_host_epoch else saved_host_epoch`, set `host.missile_epoch = next_epoch(base_epoch)`, and reset every seat's `MissileBook` (`sent_epoch = 0`, `acked_epoch = 0`, clearing per-block state). Whenever `w.missile_rev_wraps` increments, the host likewise advances `host.missile_epoch = next_epoch(host.missile_epoch)` and resets every seat's `MissileBook`. Because `rev_epoch` strictly advances modulo `65535` across save rollbacks and revision wraps, connected clients retaining higher pre-rollback `last_block_rev[]` values cleanly invalidate and resync rather than dropping post-rollback updates.

- **16-slot atomic blocks:** Partition `MISSILES_MOST = 4096` into **`MISSILE_BLOCKS = 256` atomic blocks of `MISSILE_BLOCK = 16` slots**.
  - Per-block mutation tracking in `World`: `block_change_rev: [256]u32` (bumped to `w.missile_rev` whenever any slot in block `b` is admitted or terminated).
  - Per-seat `MissileBook` (fixed `O(1)` allocation = **`7,696 B/seat`** logical field payload before alignment, `~60.1 KiB` for 8 seats):
    - `acked_rev: [256]u32` (`1,024 B`, initialized `0`),
    - `sent_revs: [256][4]u32` (`4,096 B`, initialized `0`; 4-slot ring per block recording the last 4 exact `snap_rev` values sent to this seat for block `b`),
    - `sent_ring_pos: [256]u8` (`256 B`, initialized `0`; ring write cursor `0..3`),
    - `sent_snap: [256]u32` (`1,024 B`, initialized `0`; `book.snapshots` when block `b` was last sent),
    - `sent_nonempty: [256]bool` (`256 B`, initialized `false`; `true` once a non-empty block `b` has been sent, cleared when `active_mask == 0` is confirmed),
    - `last_resync_snap: [256]u32` (`1,024 B`, initialized `0`; rate-limits client-requested resyncs to at most once per host snapshot per block),
    - `landed_cursor: u64` (`8 B`), `snapshots: u32` (`4 B`),
    - `sent_epoch: u16` (`2 B`, initialized `0`), `acked_epoch: u16` (`2 B`, initialized `0`; guarantees epoch reset delivery independently of missile occupancy).
- **Datagram & block wire layout:**
  - `PREFIX_BYTES (6)` + `KIND_MISSILES` header (`13 B`: `kind: u8 = 10`, `rev_epoch: u16`, `snap_rev: u32`, `host_tick: u32`, `block_count: u8`, `landed_count: u8`) → **`1,181 B`** payload per `1,200 B` datagram.
  - Each encoded block carries a **`5 B` header** (`block_idx: u8`, `active_mask: u16`, `new_mask: u16`) followed by `popcount(new_mask)` immutable **`20 B` launch records**: `id: u32`, `kind: u8`, `age_ticks: u16`, `qx0, qy0, qz0: 3×u16`, `qvx0, qvy0, qvz0: 3×i16`, `flags: u8`.
  - **Worst-case single block:** `5 + 16 * 20 = 325 B`. **`3` full blocks (`975 B`)** fit in a single `1,200 B` datagram (leaving `206 B` for additional launches, steady-state blocks, or landed events). Steady-state already-acked blocks cost `5 B` each (up to `236` blocks = `3,776` flying arrows in 1 datagram).
- **Eligibility, guaranteed epoch-reset delivery, `new_mask ⊆ active_mask`, & empty-block confirmation:**
  - **Guaranteed epoch delivery (even with 0 airborne missiles):** Whenever an `in_reach` seat has `book.acked_epoch != host.missile_epoch`, the host MUST emit at least one `KIND_MISSILES` datagram on each snapshot (under Priority 2's guaranteed missile floor) carrying `(rev_epoch = host.missile_epoch, snap_rev = w.missile_rev, host_tick = w.tick, block_count >= 0)` and set `book.sent_epoch = host.missile_epoch` — even when `w.missile_count == 0` and `w.missile_rev == 0` (a `19 B` framed / `47 B` wire header-only reset packet). Once the client replies with `cmd.missile_ack_epoch == host.missile_epoch` (setting `book.acked_epoch = host.missile_epoch`), an empty battle resumes `0 B/s` missile traffic.
  - Block `b` needs transmission iff: (i) `active_mask != 0` (live arrows exist), OR (ii) `active_mask == 0` AND `book.sent_nonempty[b]` AND `book.acked_rev[b] < w.block_change_rev[b]` (client has not yet confirmed the block emptied). Fresh clients with `sent_nonempty[b] == false` never receive empty blocks.
  - Bit `i` in `new_mask` is set iff bit `i` is set in `active_mask` AND `w.missile_pub_rev[b*16 + i] > book.acked_rev[b]`. Because `published_rev >= 1` is assigned at admission, tick-0 launches (`1 > 0`), rewound player releases (`release_tick < w.tick`, admitted at `published_rev > acked_rev[b]`), and rapid slot replacements (`new_pub_rev > acked_rev[b]`) are ALL guaranteed to be sent, and **`new_mask ⊆ active_mask` holds by construction**.
  - On send at `snap_rev = w.missile_rev`: set `book.sent_epoch = host.missile_epoch`; for each encoded block `b` (always with `snap_rev >= 1`), if `snap_rev` is not already present in `book.sent_revs[b][0..3]`, record `book.sent_revs[b][book.sent_ring_pos[b] & 3] = snap_rev` and advance `sent_ring_pos[b] = (sent_ring_pos[b] + 1) & 3`. Update `book.sent_snap[b] = book.snapshots`; if `active_mask != 0`, set `book.sent_nonempty[b] = true`.
- **Exact host acknowledgement validation & rate-limited resync:**
  - `uplink::Command` carries `missile_ack_epoch: u16` once (always equal to `client.rev_epoch`, even when `missile_ack_count == 0`) followed by `missile_acks` (max `MISSILE_ACKS_MOST = 16` runs of `(rev: u32, first_block: u8, blocks: u8)`, `6 B`/run).
  - Host ignores `missile_ack_epoch` and the entire `missile_acks` list unless `missile_ack_epoch == host.missile_epoch and book.sent_epoch == host.missile_epoch`. When both match, host immediately sets `book.acked_epoch = host.missile_epoch` (confirming epoch delivery even when `missile_ack_count == 0`), and rejects any run with `blocks == 0` or `first_block + blocks > 256`.
  - For each `b` in the run:
    - **Explicit resync (`ack.rev == 0`):** Rate-limited to at most once per snapshot per block (`book.last_resync_snap[b] < book.snapshots`). Resets `book.acked_rev[b] = 0`, zeros `book.sent_revs[b][0..3] = 0`, resets `book.sent_ring_pos[b] = 0`, and records `book.last_resync_snap[b] = book.snapshots`, causing the next send of block `b` to retransmit every active slot (`new_mask == active_mask`) or reconfirm empty.
    - **Exact revision confirmation (`ack.rev > 0`):** Accepted **iff `ack.rev` exactly matches one of the 4 recorded entries in `book.sent_revs[b][0..3]`** (not a mere `<=` upper bound, so unsent/forged intermediate revisions cannot poison host state). On acceptance, sets `book.acked_rev[b] = max(book.acked_rev[b], ack.rev)`, and clears `book.sent_nonempty[b] = false` if live `active_mask == 0` and `book.acked_rev[b] >= w.block_change_rev[b]`.
- **Client decode, epoch check, lost-ack convergence & unknown-slot resync:**
  - Client separates **replication membership** (`client_replicated_mask[b]: u16`, owned strictly by host `active_mask`) from visual prediction termination (when client visual prediction reaches ground or `max_flight_ticks`, it stops rendering/stepping that arrow without clearing `client_replicated_mask[b]`, preventing spurious resyncs from 1-tick prediction lead).
  - **Whole-datagram validation first:** Reject the entire datagram (apply nothing, update nothing, queue **0 acks**) on cursor truncation, `rev_epoch == 0`, `(block_count > 0 and snap_rev == 0)`, duplicate/invalid `block_idx`, `(new_mask & ~active_mask) != 0`, `id == 0`, unknown `kind >= content.missiles.len()`, `age_ticks >= kind.max_flight_ticks`, or out-of-range coordinates/flags.
  - **Epoch comparison (modular half-space over `1..=65535`):** Let `d = (int(rev_epoch) - int(client.rev_epoch) + 65535) % 65535`. If `client.rev_epoch != 0` and `d > 32767` (stale datagram from a superseded epoch arriving out of order), drop the entire datagram (queue **0 acks**). If `client.rev_epoch == 0` or `1 <= d <= 32767` (newer epoch from fresh join, save restore, or revision wrap — including rollover `65535 → 1`), atomically set `client.rev_epoch = rev_epoch`, clear the client's local missile slot table, zero `client_replicated_mask[0..255] = 0` and `last_block_rev[0..255] = 0`, and clear all local predicted arrows (both bound and unbound) before decoding blocks (so even a `block_count == 0` reset packet clears all pre-rollback missiles immediately and triggers confirmation via `uplink::Command.missile_ack_epoch`).
  - **Per-block reconciliation (`snap_rev` vs `client.last_block_rev[b]`):**
    1. **Strictly older (`snap_rev < client.last_block_rev[b]`):** Out-of-order stale block; skip completely (no mutation, **no ack**).
    2. **Validated duplicate (`snap_rev == client.last_block_rev[b]`):** If `active_mask == client_replicated_mask[b]` (including empty-block `0 == 0` confirmation), skip slot mutation AND **re-queue ack `(client.rev_epoch, snap_rev, b)`** so lost acknowledgements converge even when no further missile mutation occurs. If `active_mask != client_replicated_mask[b]`, trigger the resync path below.
    3. **Newer revision (`snap_rev > client.last_block_rev[b]`):** First verify that every retained active slot already exists locally: `(active_mask & ~new_mask & ~client_replicated_mask[b]) == 0`.
       - **If any retained slot is unknown:** Reject block `b` without partial apply (do NOT advance `last_block_rev[b]`, do NOT ack `snap_rev`), clear local slots of block `b` (`client_replicated_mask[b] = 0`, `last_block_rev[b] = 0`), and queue explicit resync `(client.rev_epoch, rev = 0, b)`.
       - **Otherwise (valid atomic apply):** Set `last_block_rev[b] = snap_rev`, `client_replicated_mask[b] = active_mask`, clear every slot with `active_mask` bit `0`, install/replace every slot with `new_mask` bit `1`, retain already-known slots with `active_mask == 1, new_mask == 0`, and queue ack `(client.rev_epoch, snap_rev, b)`.
- **Reconnect & unreachability reset:**
  - Fresh join / `goes_on == false` (`forget(player)`): zero `acked_rev`, `sent_revs`, `sent_ring_pos`, `sent_snap`, `sent_nonempty`, `last_resync_snap`, `sent_epoch`, `acked_epoch`, and set `landed_cursor = current_landed_seq`. Every active block immediately resends cleanly under the scheduler; once the seat confirms `host.missile_epoch`, empty battles cost `0 B`.
  - Temporary unreachability (`not host.in_reach(player)`): skip `KIND_MISSILES` and `LandedEvent`s completely (**`0 B/s`**). When `in_reach` resumes (`goes_on == true`), advance `landed_cursor = max(landed_cursor, current_landed_seq - LANDED_PER_SNAP_MOST)` so no landed backlog floods the link while dirty/emptied blocks catch up inside the scheduler.

#### C. Bounded Visual Landed Missiles

- **Host:** Single fixed ring `landed: [1024]LandedEvent` with monotonic `landed_seq: u64` (`24,576 B` global, zero per-client retention, not persisted in saves). Each `LandedEvent` (`17 B` body/shield, `15 B` ground) carries `missile_id: u32`, `kind: u8`, `surface: u8`, `victim: 24-bit agent id`, body-local `(bx, by, bz): 3×i16` (or ground `(x, y)`), and impact `(yaw: u8, pitch: i8)`.
- **Delivery:** Best-effort (no retransmission), capped at `LANDED_PER_SNAP_MOST = 64` newest events within `LANDED_TTL_TICKS = 15` (`0.5 s`), packed only into leftover bytes after active missile blocks.
- **Client:** Fixed-cap stuck-missile ring (1,024 total, max 6 per body/shield) with oldest-eviction and TTL fade. Respects the gore switch (`D-PVTOV3P2MKUUD6FJ`): body/horse stuck visuals are suppressed client-side when gore is off, while shield and ground arrows remain visible.

#### D. Shared Per-Seat Bandwidth Scheduler & Worst-Case Budget Proof (`D-HIF5COZLUTITDA4D`)

Rather than giving missiles an independent upload cap that could stack above `3.000 Mbit/s` on top of busy melee agent traffic, **every seat's downstream traffic shares one unified per-seat budget scheduler** enforcing `<= upload_mbit_per_player` (`3.000 Mbit/s` at `20 Hz` = **`18,750 B/snap`**, tracked over a unified 1-second sliding-window ledger = `375,000 B/s`, counting `framed_bytes + udp_ip_header_bytes (28 B)` for EVERY downstream datagram on ALL simulation ticks):

1. **Priority 1 — `KIND_FIGHT` (all 30 Hz ticks):** Always sent first (gameplay verdicts; probe-observed peak `0.002–0.004 Mbit/s` = `250–500 B/s`). **Every `KIND_FIGHT` datagram emitted on both 20 Hz snapshot ticks AND non-snapshot 30 Hz ticks** is debited (`framed_bytes + 28 B`) directly from that seat's 1-second sliding-window ledger (`375,000 B/s`), so Priority-1 traffic is fully accounted for inside the `3.000 Mbit/s` cap.
2. **Priority 2 — Guaranteed missile floor (`1,228 B/snap` = 1 datagram = `0.196 Mbit/s`):** Reserved before optional far-agent blocks so removals, starvation-aged blocks, and nearby arrows are never starved by melee agent bursts.
3. **Priority 3 — `KIND_SNAPSHOT` agent blocks:** Consumes up to `max(0, seat_budget_remaining - missile_floor)`, deducting exact wire bytes (`framed_bytes + 28 B`) of every agent datagram emitted.
4. **Priority 4 — `KIND_MISSILES` + `LandedEvent`s:** Consumes up to **`min(seat_budget_remaining, MISSILE_SNAP_CAP)`**, where `MISSILE_SNAP_CAP = 3 * 1,228 = 3,684 B/snap` (`0.589 Mbit/s` cap on heavy seats, strictly bounded by `seat_budget_remaining` so combined output `KIND_FIGHT + KIND_SNAPSHOT + KIND_MISSILES` can **never** exceed `3.000 Mbit/s`).
   - **Combined worst-case proof on busiest measured clash seat:** `2.210 Mbit/s` (agents) + `0.004 Mbit/s` (observed peak fight across all seats/ticks) + `0.589 Mbit/s` (3-datagram missile cap) = **`2.803 Mbit/s <= 3.000 Mbit/s`** (`0.197 Mbit/s` headroom). Even if agent demand spiked higher, Priority 3 caps agents at `seat_budget_remaining - missile_floor` and Priority 4 clamps missiles to remaining budget, preserving `<= 3.000 Mbit/s` strictly.
   - **Sub-priorities & fair Tier-1 starvation drain inside `KIND_MISSILES`:**
     - *Tier 1 (Removals & overdue dirty blocks — strict FIFO fairness):* Includes every block with cleared `active_mask` bits / newly emptied (`acked_rev < block_change_rev`) OR any dirty active block unsent for `>= STARVE_SNAPS` (`4` snapshots = `200 ms`). Within Tier 1, blocks are ordered strictly by **oldest `book.sent_snap[b]` ascending** (never-sent `0` oldest), tie-breaking by lowest `block_idx` ascending. Because every sent block updates `book.sent_snap[b] = book.snapshots` (moving to the back of Tier 1), no overdue block can be leapfrogged indefinitely; Tier 1 drains in deterministic FIFO rounds (`<= ceil(tier1_blocks / blocks_per_snap)` snapshots).
     - *Tier 2 (Unacked launches, nearest-first):* Remaining blocks with `new_mask != 0`, ordered ascending by squared 2D distance from the player's avatar to the block's nearest active arrow.
     - *Tier 3 (Steady-state heartbeats):* Unchanged already-acked active blocks (`5 B` each) sent every `far_every` snapshots.
     - *Tier 4 (Best-effort `LandedEvent`s):* Newest visual landings within remaining bytes.
- **1,000-arrow simultaneous burst accounting (ideal packing vs. guaranteed floor):**
  - `1,000` simultaneous launches packed contiguously fill `ceil(1000 / 16) = 63` blocks (`62 × 325 B + 1 × 165 B = 20,315 B` payload), requiring **`21` datagrams** (`20 × 3 = 60` full blocks at `975 B <= 1,181 B` + 21st datagram carrying `2` full + `1` partial = `815 B`).
  - **Ideal-case packing calculation** (contiguous slot allocation, full `3`-datagram `MISSILE_SNAP_CAP` available per snapshot, zero packet loss, no competing removals): **`7` snapshots (`350 ms`)** with zero budget breach (`<= 2.803 Mbit/s` combined on busiest clash seat), delivering the `9` nearest blocks (`<= 144` arrows belonging to those 9 blocks; note nearest-first orders blocks by each block's closest arrow, not individual arrows globally) on snapshot 1 (`50 ms`).
  - **Guaranteed-floor worst case** (heavy agent traffic clamping missiles to the `1` datagram/snap = `1,228 B` guaranteed floor): **`>= 21` snapshots (`>= 1.05 s`)** for contiguous packing, and longer under fragmented free-list allocation, competing removals, or packet loss/retransmissions.
  - **Untested M3 gate:** The throwaway probe below measured steady-state sustained volleys (`~556` launches/s) without the shared scheduler; **synchronized 1,000-arrow burst + reconnect catch-up + 5% packet loss + lost-ack convergence + empty-world rollback + epoch rollover (`65535 → 1`) under the shared scheduler** is a mandatory verification gate in `s-arrows-seen` / `s-archer-gates`.

#### E. Protocol & Full Uplink Size Proof (`core/net/uplink.pmr`, `core/net/handshake.pmr`)

- Bump `handshake::VERSION` (`21 → 22+` per slice changing wire format).
- Widen `uplink::EventKind` tag byte from 2-bit kind + 6-bit aim to **4-bit kind + 4-bit payload**:
  - `kind ∈ 0..15`: existing `Guard(0), Cock(1), Blow(2), Way(3)` + appended `Swap(4), Draw(5), Loose(6), CancelDraw(7)` (`8 <= 16`).
  - `payload ∈ 0..15`: `aim + 1` (`0..8`, fits since `AIMS_MOST = 8`) for melee kinds; `target_slot` (`0..3`) for `Swap`; initial `pitch_bucket` (`0..15`) for `Draw`; `0` (fail-closed) for `Loose` and `CancelDraw`.
  - `Loose` payload adds `yaw: u8`, `pitch: i8`, `x_steps: u16`, `y_steps: u16` (**`13 B` total per `Loose` event; NO client-supplied `draw_ticks`**).
- Cap repeated unacked orders per command at `ORDERS_PER_COMMAND_MOST = 16` (matching `EVENTS_MOST = 16` and `ACKS_MOST = 64`), and append `missile_ack_epoch: u16` (`2 B`) + `missile_acks` (`MISSILE_ACKS_MOST = 16` runs × `6 B`).
- **Complete worst-case uplink datagram byte proof (against `core/net/uplink.pmr:165–204` + `handshake.pmr:107`):**
  - `PREFIX_BYTES (6) + KEY_BYTES (8)` = `14 B`
  - `KIND_COMMAND (1) + newest: u32 (4)` = `5 B`
  - `steer_count (1) + max 16 redundant steers × 3 B` = `49 B` (`10 B` at base `input_redundancy = 3`)
  - `order_count (1) + max 16 FormMarch orders × 12 B` = `193 B`
  - `ack_count (1) + 64 agent ack runs × 7 B` = `449 B`
  - `missile_ack_epoch (2) + missile_ack_count (1) + 16 missile ack runs × 6 B` = `99 B`
  - `turn_ack (4) + fight.seen (4) + fight.verdict_ack (2)` = `10 B`
  - `event_count (1) + 16 Loose events × 13 B` = `209 B`
  - `stance.watching (1) + stance.number (4)` = `5 B`
  - **Absolute worst-case total = `1,033 B <= 1,200 B`** (`167 B` headroom at shipped `datagram_bytes = 1200` even with every limit simultaneously maxed!).
- **Configurable `wire.datagram_bytes` fail-closed fit check (`core/net/content.pmr#fit`):** Because `core/net/content.pmr:219` allows mods to configure smaller `wire.datagram_bytes`, `fit` MUST fail closed unless BOTH: (a) `wire.datagram_bytes >= worst_command_bytes(net)` (`1,033 B` at shipped caps, scaling with configured redundancy/ack/event caps), AND (b) `wire.datagram_bytes >= PREFIX_BYTES (6) + KIND_MISSILES_HDR (13) + MAX_MISSILE_BLOCK (325) = 344 B` so at least one full 16-slot missile block always fits in a datagram.

---

### 7. Player Bow Action Lifecycle & Exact Rewind Lag Compensation (`s-avatar-bow`)

Consistent with `D-FGZVB444O5T66XOK` and the agreed rule (*"rewind to the tick of the release as the player saw it, and the arrow then flies in host time"*):

#### A. Authoritative Player Bow Lifecycle (`core/net/fight.pmr`)

- **Contiguous event-ID stream:** `Swap`, `Draw`, `Loose`, and `CancelDraw` travel inside `fight::hear`'s existing strictly contiguous `u16` widened event-ID stream (`id == at.taken + 1 <= bytes::NUMBER_MOST`, `fight.pmr:344–366`). Pre-ownership events (`stamp < at.owned_since`) are ignored (and `Loose` emits `Verdict(id, Fate.Rejected)` so prediction reconciles cleanly).
- **Authoritative `DrawState` on `fight::Seat` (persisted in `core/save/host.pmr`):**
  `draw_active: bool`, `draw_start: int`, `draw_slot: u8`, `draw_agent: int`.
- **Transitions & melee lockout guards:**
  - **Melee event lockout (`Cock`, `Way`, `Blow`, `Guard`):** Existing melee handlers MUST all require `w.swap_ticks[avatar] == 0`. `Cock`, `Way`, and `Blow` additionally require `not active_slot.is_ranged`. `Guard` additionally requires a guard-capable active loadout (`not active_slot.is_ranged`, or a future 1h ranged weapon paired with a shield) and unconditionally cancels `draw_active = false` (0 ammo spent).
  - `Swap { target_slot }`: valid iff alive, `stamp >= at.latest_stamp`, `target_slot ∈ 0..weapon_count-1`, `target_slot != active_slot`, `swap_ticks == 0`, not `swinging_at`. Advances `at.latest_stamp = stamp`, cancels any active melee cock, guard, or `draw_active` (0 ammo spent), starts `swap_ticks`, updates `active_slot`, and refreshes skill curves.
  - `Draw { pitch_bucket }`: valid iff `(not at.draw_active or drawn - at.draw_start >= max_hold_ticks)`, `stamp >= at.latest_stamp`, alive, `swap_ticks == 0`, active slot is ranged (and `mounted_allowed` if mounted), `has_ammo(w, avatar, active_slot)`, `drawn >= at.ready` (where `drawn = clamp(event.stamp, max(w.tick - judge.rewind, at.owned_since), w.tick)`), not `swinging_at`, and `guard_at < 0`. Advances `at.latest_stamp = stamp`, sets `draw_active = true`, `draw_start = drawn`, `draw_slot = active_slot`, `draw_agent = avatar`, `w.draw_ticks[avatar] = max(1, w.tick - drawn + 1)`, `w.draw_pitch[avatar] = pitch_bucket`. Consumes **0 ammo**.
  - `CancelDraw`: if `at.draw_active` and `stamp >= at.latest_stamp`, advances `at.latest_stamp = stamp` and clears `draw_active = false`, `w.draw_ticks[avatar] = 0`. Consumes **0 ammo**.
  - **Unconditional invalidation (0 ammo spent):** `Guard`, `Cock`, `Swap`, avatar death (`clear_dead_combat`), `fight::on_embody` (takeover/release), `fight::restart` (fresh rejoin), and edited-save slot/role changes all clear `draw_active = false` and `w.draw_ticks[avatar] = 0`.
  - **`Loose { yaw, pitch, x_steps, y_steps }` (no client `draw_ticks`):**
    1. Immediately capture and clear `was_active = at.draw_active; set at.draw_active = false; set w.draw_ticks[avatar] = 0` (making duplicate same-stamp releases impossible).
    2. Validate ALL of: `was_active`, `at.draw_agent == avatar`, `at.draw_slot == w.active_slot[avatar]`, `at.draw_start >= at.owned_since`, `stamp >= at.latest_stamp`, `stamp >= at.draw_start`, alive, `swap_ticks == 0`, active slot ranged, `has_ammo(w, avatar, active_slot)`, **effective cadence `eff_min_draw_ticks <= (stamp - at.draw_start) <= weapon.max_hold_ticks`** (computed via `skills::resolve_ranged_cadence`, never trusting client duration), **strict rewind validity `stamp >= max(w.tick - judge.rewind, judge.history.oldest())` and `stamp <= w.tick`** (never silently clamping unavailable or shallow restored ticks; if `stamp < w.tick`, also require `history.owner_at(stamp, avatar) == seat` and `history.alive_at(stamp, avatar)`), `pitch ∈ [min_pitch_deg, max_pitch_deg]`, and **guaranteed pool capacity `w.missile_count < MISSILES_MOST`** checked BEFORE spending ammo!
    3. **On any validation failure:** consume **0 ammo**, spawn no missile, emit `Verdict(id, Fate.Rejected, 0)` (client removes its predicted ghost arrow immediately and reconciles ammo from `AvatarState.ammo_left`).
    4. **On acceptance:** call `spend_ammo(w, avatar, active_slot)` (exact 1 ammo if finite, no-op if unlimited), set `at.latest_stamp = stamp`, `at.ready = stamp + eff_reload_ticks`, trust `(client_x, client_y)` within `judge.trust_m` and `yaw` within `judge.trust_steps` of rewound avatar state (falling back to rewound host pos/face when outside, clamped by rider torso limit when mounted, matching `fight.pmr:424–436`), construct canonical quantized launch state `(qx0..qvz0)`, and execute `[stamp, w.tick)` handoff below.
- **Extended `fight::Verdict` & `fight::Fate` (`core/net/fight.pmr`):**
  - `Fate` (`u8` wire field): `{ Hit, Blocked, Miss, Rejected, Launched }`.
  - `Verdict` adds `missile_id: u32` (`0` for non-`Launched`; encoded as `+4 B` on the wire **only when `fate == Fate.Launched`**, fail-closed to `none` on decode if `fate == Fate.Launched and missile_id == 0`; persisted with outstanding verdicts in `core/save/host.pmr`).
  - **Client predicted-to-authoritative reconciliation (keyed strictly by `(event_id, missile_id)` — zero heuristic matching):**
    Each local `Loose` creates a predicted visual entry keyed by its outgoing event `id` (and tracks a small fixed 64-entry ring of recently received `LandedEvent.missile_id`s). All four arrival orders resolve cleanly:
    1. **`Verdict(id, Fate.Launched, M)` arrives BEFORE `KIND_MISSILES` carries `M`:** Bind the predicted entry for `id` to `missile_id = M` and record `launched_host_tick = down.tick`. If `M` is already in the recent `LandedEvent` ring, retire the predicted entry immediately; otherwise keep rendering it until `KIND_MISSILES` installs `M` (seamless handover to authoritative slot, zero duplicate arrow).
    2. **`KIND_MISSILES` carrying `M` arrives BEFORE `Verdict(id, Fate.Launched, M)`:** When `Verdict(id, Fate.Launched, M)` arrives and `M` is already present in the client's replicated missile table, immediately retire the predicted entry for `id` (replicated slot owns display).
    3. **`M` terminates (impact/OOB/expiry) before its `KIND_MISSILES` block reaches the client:** Retire the bound predicted entry as soon as ANY of: (a) `LandedEvent(M)` arrives, (b) a `KIND_MISSILES` datagram with `host_tick >= launched_host_tick + 2 * snap_ticks` arrives without `M` present (bounding ghost lifetime even if both `KIND_MISSILES` and best-effort `LandedEvent` were dropped), (c) client local visual prediction terminates (ground/expiry), OR (d) `client.rev_epoch` advances.
    4. **`Verdict(id, Fate.Hit | Blocked | Miss | Rejected, 0)` (or takeover / reconnect / epoch advance):** Immediately retire the predicted entry for `id` (on `Rejected`, also reconcile HUD ammo from `AvatarState.ammo_left`).

#### B. Exact Historical Collision Stands & `[release_tick → w.tick)` Handoff (`core/net/rewind.pmr`)

`contact-hits-cost/core/battle/strikes.pmr:21–59` computes each agent's collision `Stand` using horse heading for mounted bodies and normalized `next_vel` for moving AI infantry (above `TURNS_ABOVE_MPS`), NOT quantized combat `face`. Recording only `slot` and `pose` in `rewind::History` is therefore insufficient.

1. **Exact collision-stand recording in `rewind::History`:**
   At the end of tick `t → t+1` (right after `sim::resolve`, while `w.stands[]` still holds the exact post-`Work.Stand` stands used during `t → t+1`), record per agent `a` at slot `t + 1`:
   - Existing: `x, y: f32`, `guard: i32`, `face: u8`, `heading: u8`, `kind: u8`, `owner: u8`.
   - Added exact stand fields (`13 B/agent/tick` ≈ `2.4 MB` at 5,000 agents × 37-tick depth):
     - `stand_form: u16` (`w.stands[a].form`, already indexing `(entry, active_slot)`),
     - `stand_pose: u16` (`w.stands[a].pose`),
     - `stand_face_x: f32`, `stand_face_y: f32` (exact unit vector from `w.stands[a]`),
     - `alive_at_step: u8` (`1` iff agent had `w.health[a] > 0.0` at the START of tick `t → t+1`, before `sim::resolve` kills).
   - Provide explicit `history.has_tick(t)` (`t >= history.oldest() and t <= history.newest`) instead of relying on `base_of`'s silent clamping.
2. **Step-by-step fast-forward over `k ∈ [release_tick, w.tick)`:**
   - If `release_tick == w.tick` (0-tick lag): 0 fast-forward ticks; admit directly into `w.missiles` with assigned `missile_id = M` and `published_rev = (w.missile_rev += 1)`, and emit `Verdict(id, Fate.Launched, M)`.
   - Otherwise, for each step `k = release_tick .. w.tick - 1`:
     - Advance missile `P(k) → P(k + 1)` with exact ground/OOB clamp `t_end` (§2).
     - Candidate lookup uses a **direct linear scan over `other ∈ 0..w.count`** reading ONLY `rewind::History[k]` and `rewind::History[k + 1]` (never the live spatial grid, whose positions are at `w.tick`), preceded by the tick-level vertical cull `min(z0, z1_eff) > table.tallest_m + box_pad` and a 2D segment-AABB reject.
     - For each candidate with `other != avatar` and `history.alive_at_step[k + 1][other] == 1`, reconstruct the exact historical `Stand` at `k + 1`: `Q0 = (history.x[k], history.y[k])`, `Q1 = (history.x[k + 1], history.y[k + 1])`, `went = Q1 - Q0`, `form = stand_form[k + 1]`, `pose = stand_pose[k + 1]`, `face = (stand_face_x[k + 1], stand_face_y[k + 1])`, and run the exact same `Q1_eff` + `Ball` + `contact::meets_segment` earliest-hit pipeline (§2).
3. **Separating historical interception from live damage eligibility (no ghosting):**
   - A target with `alive_at_step[k + 1] == 1` that intercepts the arrow **always terminates the arrow at `k + 1`** (even if that target died later between `k + 1` and `w.tick` — it never becomes transparent to hit someone behind it):
     - `Part.Shield` (`shield_stops == true`): stops arrow, `damage = 0`, emits `LandedEvent(Surface.Shield)` + `Verdict(id, Fate.Blocked, 0)`.
     - Body/Horse part AND `w.health[victim] > 0.0` at live `w.tick`: applies live damage (and kill handling if fatal), emits `LandedEvent(Surface.Body | Surface.Horse)` + `Verdict(id, Fate.Hit, 0)`.
     - Body/Horse part AND `w.health[victim] <= 0.0` already at live `w.tick`: arrow still stops there (0 damage, no double-kill), emits corpse `LandedEvent` + `Verdict(id, Fate.Miss, 0)`.
   - Ground hit / OOB / max-flight expiry during `[release_tick, w.tick)`: emits `LandedEvent(Surface.Ground)` (if ground) + `Verdict(id, Fate.Miss, 0)`.
   - Still airborne at `w.tick`: admitted into `w.missiles` at its exact `w.tick` position/velocity with assigned `missile_id = M`, `release_tick = stamp`, `age_ticks = w.tick - stamp`, canonical `(qx0..qvz0)`, and fresh `published_rev = (w.missile_rev += 1)`, emitting `Verdict(id, Fate.Launched, M)`.
   - Rewind fast-forward CPU cost will be benchmarked directly in `s-avatar-bow` (not extrapolated from the AI-only probe).

---

### 8. Save Versioning, Content Digest & `Under.EditedContent` Normalization

- Every slice adding saved state bumps `core/save/header.pmr#VERSION` (`24 → 25+`), refusing older saves with an explicit version reason (`PILLARS.md`).
- **`core/save/battle.pmr`:**
  - Continues reconstructing `w.kind[agent]` via `world::arm` (never saving raw unit indices).
  - Persists per-agent `active_slot`, `swap_ticks`, `ammo_pool_left[0..AMMO_POOLS_MOST-1]`, `draw_ticks`, `draw_pitch`; per-formation `shoot_target`, `hold_fire`, `shoot_override`; per-saved-unit-entry finite ammo pool keys `(ammo_source, missile_id_str, stack_ordinal)` for `p ∈ 0..AMMO_POOLS_MOST-1`; `saved_tick_hz: u32`, `saved_gravity_mps2: f32`, and per-saved-missile-kind `(id_str: Str, drag_k: f32)`; `next_missile_id`, `missile_rev`, `missile_rev_wraps`, `block_change_rev[0..255]`, FIFO `free_slots` queue order, and all active missile slots (including `id`, `published_rev`, `kind`, `shooter`, `side`, `weapon_slot`, `release_tick`, `age_ticks`, canonical `(qx0..qvz0)`, live `(x..vz)`, `base_damage`, `flags`). Does NOT save the visual-only `landed` ring.
- **`core/save/host.pmr`:**
  - Persists `host.missile_epoch: u16` (validated `1..=65535` on load). On **every save restore** (exact or edited), the host advances strictly using modular ordering from the live connected session's epoch (`base_epoch = if live_host_epoch != 0 then live_host_epoch else saved_host_epoch`, `host.missile_epoch = next_epoch(base_epoch)`) and resets every seat's `MissileBook` (`sent_epoch = 0, acked_epoch = 0`), triggering confirmed `KIND_MISSILES` epoch delivery even when the restored world has 0 airborne missiles (§6B).
  - `rewind::put`/`get` persists `stand_form`, `stand_pose`, `stand_face_x`, `stand_face_y`, and `alive_at_step`.
  - `fight::put`/`get` persists `DrawState` (`draw_active`, `draw_start`, `draw_slot`, `draw_agent`) and outstanding `Verdict` entries including `missile_id: u32` (for `Fate.Launched`).
- **Explicit `Under.EditedContent` remapping rules:**
  - *Active missiles (preserving canonical replay & drag-stability invariants):* Map each saved missile's `kind` by its saved string ID against edited `missiles.json`. Drop the in-flight missile cleanly (return slot to FIFO free queue, bump `block_change_rev[b]`) if ANY of: (1) `tick_hz != saved_tick_hz` (integrator `dt = 1.0 / f32(tick_hz)` changed, breaking canonical replay from `(qx0..qvz0)` over `age_ticks` and changing drag stability), (2) `gravity_mps2 != saved_gravity_mps2`, (3) the missile kind was removed OR `new_kind.drag_k != saved_kind.drag_k` (preventing host/client trajectory divergence from `(qx0..qvz0)` and preventing stability-bound violations), (4) `age_ticks >= new_kind.max_flight_ticks`, OR (5) `(x, y)` lies outside edited `[0, width] × [0, height]` or `z <= 0.0`. Non-physics edits (unchanged `tick_hz`, `gravity_mps2`, and `drag_k`, e.g. editing damage, speed-scaling, part multipliers, `shield_stops`, `kill_kind`, `radius_m`) preserve all valid airborne missiles with bit-identical canonical replay.
  - *Weapon slots & ammo pools (preserving dormant bearer pools & handling reordered pools):* Reconstruct `w.kind[agent]` via `world::arm`. Determine each agent's authoritative ammo-pool owner entry `pool_entry`: **`troop.entry_of(agent)` when `w.bears[agent]` is true** (so a standard bearer's dormant ranker pools are NEVER clamped against `troop.bearer`'s absent pools and survive later takeover), else `w.kind[agent]` (whose finite pool keys match `troop.entry_of(agent)` by §1 Rule 7). For each new finite pool `p_new` in `pool_entry` (`ammo_pool_cap[p_new] > 0`), find the saved pool index `p_old` matching `pool_entry.ammo_pool_key[p_new]`: if found, set `new_left[p_new] = min(saved_left[p_old], pool_entry.ammo_pool_cap[p_new])`; if newly added, initialize `new_left[p_new] = pool_entry.ammo_pool_cap[p_new]`; zero all unused pool indices (`ammo_pool_cap[p] == 0`, including melee and unlimited `-1` kits). Validate `active_slot` against `w.kind[agent]`: if `active_slot >= new_kind.weapon_count` or the slot's role (`is_ranged`) changed while drawing/winding, reset `active_slot = 0` and clear `draw_ticks`, `swap_ticks`, `cocked`, `wind`, `guard`; clamp `swap_ticks` to edited `new_swap_ticks` and clear `draw_ticks` if `draw_ticks > new_max_hold_ticks`.
  - *Formation ranged orders:* Clear `shoot_target = -1, shoot_override = false` if `shoot_target` is out of range, friendly, or dead.
  - *Rewind stand history:* Because edited `bodies.json`/`poses.json`/`units.json` can renumber `form` and `pose` indices, under `Under.EditedContent` invalidate pre-edit stand history by setting `history.first = w.tick` and re-recording only tick `w.tick` from restored `w` (preventing stale `stand_form`/`stand_pose` dereferences).
  - *Pending player draws:* If `draw_active` references a slot that is out of bounds, no longer ranged, or satisfies `not has_ammo(w, avatar, active_slot)` after normalization, clear `draw_active = false` and `w.draw_ticks[avatar] = 0`.
- **Content digest:** `content/battle/missiles.json` and the render contact-shape inputs (`bodies.json`, `poses.json`, `render/units.json`) are hashed into `battle.digest` (`agreed_digest`) so host and clients always agree on hit geometry.

---

## Alternatives Considered

1. **Extend `BrainStyle` with `Archer` and `Skirmisher` (future consequence of `D-PQKRP7TP742ZRI5A`) vs. Weapon-driven ranged AI + optional `brains.json#ranged` section:**
   *Lost:* Adding `BrainStyle` variants couples melee fighting style to ranged equipment and causes combinatorial churn across levy archers, retainer archers, shielded javelin skirmishers, and future mounted archers. Weapon-driven shooting + optional `ranged` section composes cleanly with any melee `BrainStyle` and any troop kit.
2. **Fire-and-forget "arrow launched" net events vs. Publication-revisioned 16-slot atomic blocks (`KIND_MISSILES`) under a shared per-seat scheduler:**
   *Lost:* Fire-and-forget events drop arrows silently under packet loss and cannot populate airborne volleys on join, reconnect, or save resume. 32-slot blocks (649 B max) only packed 1 full block per 1,200 B datagram and an uncoupled missile cap could stack above 3.0 Mbit/s. 16-slot blocks (325 B max, 3 full blocks/datagram) with monotonic `published_rev` and a shared per-seat upload scheduler guarantee exact recovery, rewound-launch safety, and a strict `<= 3.000 Mbit/s` combined bound.
3. **Preserve raw soldier kit across takeover vs. Retain `world::arm` captain-entry replacement with troop slot/pool parity:**
   *Lost:* Breaking `world::arm` would diverge from `core/save/battle.pmr`, `client/served.pmr`, captain visual identity, and `L-THJVU2UYSQ3XTF2T`. Retaining `world::arm` with fail-closed troop captain/set slot parity and shared ammo pools preserves ammo without duplication, handles `bearer ↔ captain` cleanly, and makes historical `snapshot::held` ranged decoding unambiguous.
4. **Spawn player arrow at `w.tick` without stepping `[release_tick → w.tick)` vs. Fast-forward over `[release_tick → w.tick)` against exact historical `Stand`s:**
   *Lost:* Spawning at `w.tick` without fast-forwarding makes point-blank shots at moving targets lag by RTT; reconstructing stands from quantized combat `face` disagrees with `strikes.pmr`'s velocity/horse orientation. Recording exact post-`Work.Stand` stand data in `rewind::History` matches live hit geometry while keeping medium/long shots in live host time.

---

## Throwaway Volley + Melee Probe Plan & Pre-Stated Disproving Bounds

Before committing to the architecture, a throwaway probe branched from `contact-hits-cost` (`8846739`) runs on `deb19.lan` (**strictly quiet: `load1 <= 0.30` verified before EVERY block**, governor `performance`, median of 5 repeats) on **1, 2, and 4 threads**, both headless and serving **8 seats** (7 active `in_reach` seats + 1 unreachable seat).

- **Probe scenario:** 5,000 agents (`4,000` melee combatants clashing in dense formation crush + `1,000` archers in 4 `archer_line` groups of 63×4 at ~130 m range firing sustained volleys at 1 shot / 1.8 s ≈ 556 launches/s, sustaining ~1,250–1,320 concurrent airborne missiles hitting bodies and shields at rest/guard, plus 1% packet loss + 100 ms RTT ack feedback on wire accounting).
- **Modes measured:**
  - **Branch A (`26b-contact` adopted rule: `inside=counts, clash=any`):** 1t/2t/4t headless, 1t/2t/4t served, and 4t unculled brute-force oracle.
  - **Branch A (`consistent` `8846739` baseline: `inside=ignored, clash=guarding`):** 1t/2t/4t headless, 1t/2t/4t served, and 4t unculled brute-force oracle.
  - **Branch B (missile-only shapes, melee `Strike` off):** 1t/2t/4t headless and 1t/2t/4t served.

### Pre-Stated Disproving Bounds (Committed Before Measurement)

Derived strictly from `D-BL4EQ7G7ZG3F3M3I` (8 ms p99 sim gate), `D-HIF5COZLUTITDA4D` (3 Mbit/s per player, 1,200 B datagram), and `L-SAG26UYNULBIZRSI`:

1. **Sim tick p99 (5,000 agents, median of 5 strictly quiet runs on `deb19.lan` with `load_before <= 0.30`):**
   - **Branch A (shared contact hits + 1,000-archer volley):** Disproved if headless or 8-seat served p99 **> 8.0 ms** on **4 threads** or **2 threads** (1t also measured against **8.0 ms**).
   - **Branch B (missile-only shapes + 1,000-archer volley):** Disproved if headless or 8-seat served p99 **> 8.0 ms** on **1, 2, or 4 threads**.
2. **Wire upload & unreachable seat (`D-HIF5COZLUTITDA4D`):**
   - Disproved if any active `in_reach` seat exceeds **3.0 Mbit/s** sustained upload (agents + fights + `KIND_MISSILES` + `LandedEvent`s + 28 B UDP/IP headers), OR any framed datagram exceeds **1,200 B**, OR the unreachable seat receives **> 0 B** of missile/landed traffic or grows host memory beyond fixed allocation.
3. **Determinism & zero-false-negative prefilter oracle:**
   - Disproved if `world::digest` differs across **1t, 2t, 4t**, OR if the volley produces **0 shield stops** or **0 body hits**, OR if any missile hit differs from an unculled brute-force solid check over the verification window.

---

## Probe Results (`deb19.lan`, Strictly Quiet Suite)

Executed on `deb19.lan` (`Intel Core i5-7500 @ 3.40 GHz`, 4 physical cores, Debian 6.12, CPU governor `performance`) with a **strict `load1 <= 0.30` cool-down gate verified before EVERY single block** (`load_before ∈ [0.08, 0.30]` across all 18 timing blocks and both oracle runs; raw log `deb19-volley-probe-quiet.log`). Built on `contact-hits-cost` (`8846739`), `--skip 120 --ticks 600` (5,000 agents: 4,000 dense `press` melee at `x=148/152` + 1,000 archers in 4 `archer_line` groups of 63×4 at `x=20/280`, ~130 m range, ~1,257–1,279 concurrent airborne arrows; served mode runs 8 seats = 7 active `in_reach` with 1% packet loss + 100 ms RTT ack feedback + 1 unreachable seat). Repeat-to-repeat p50 spread `(max - min) / median` stayed `0.6%–2.5%` on 16/18 blocks and `6.5%–6.8%` on the two 4t Branch A headless blocks (exact per-block spreads shown below).

### 1. Simulation & Host Timings (Median of 5 Strictly Quiet Repeats, ms)

| Mode & Contact Rule | Threads | `load_before` | Sim p50 *(spread)* | **Sim p99** | 8.0 ms Gate | `stand` p99 | `strike` p99 | `missile` p50/p99 | `resolve` p99 | `missile_snap` (7 seats) p99 | `host_total` p99 (33.3 ms tick) |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **Branch A headless** (`26b-contact` adopted: `inside=counts, clash=any`) | 1t | 0.08 | 3.601 *(0.6%)* | **5.660** | **PASS (+2.340)** | 0.144 | 2.700 | 0.137 / 0.182 | 0.228 | — | — |
| **Branch A headless** (`26b-contact` adopted: `inside=counts, clash=any`) | 2t | 0.28 | 2.253 *(0.6%)* | **3.281** | **PASS (+4.719)** | 0.100 | 1.391 | 0.100 / 0.150 | 0.241 | — | — |
| **Branch A headless** (`26b-contact` adopted: `inside=counts, clash=any`) | 4t | 0.28 | 1.566 *(6.8%)* | **2.289** | **PASS (+5.711)** | 0.095 | 0.868 | 0.090 / 0.138 | 0.229 | — | — |
| **Branch A served 8 seats** (`26b-contact` adopted: `inside=counts, clash=any`) | 1t | 0.30 | 3.988 *(1.5%)* | **5.869** | **PASS (+2.131)** | 0.145 | 2.557 | 0.138 / 0.179 | 0.270 | 0.273 | 12.308 *(agents 6.553)* |
| **Branch A served 8 seats** (`26b-contact` adopted: `inside=counts, clash=any`) | 2t | 0.27 | 2.643 *(2.1%)* | **3.596** | **PASS (+4.404)** | 0.097 | 1.330 | 0.100 / 0.149 | 0.272 | 0.275 | 10.015 *(agents 6.579)* |
| **Branch A served 8 seats** (`26b-contact` adopted: `inside=counts, clash=any`) | 4t | 0.28 | 1.996 *(0.9%)* | **2.762** | **PASS (+5.238)** | 0.100 | 0.855 | 0.111 / 0.173 | 0.273 | 0.271 | 9.285 *(agents 6.588)* |
| **Branch A headless** (`consistent` `8846739`) | 1t | 0.26 | 4.281 *(0.8%)* | **6.348** | **PASS (+1.652)** | 0.142 | 3.496 | 0.136 / 0.181 | 0.225 | — | — |
| **Branch A headless** (`consistent` `8846739`) | 2t | 0.28 | 2.607 *(0.8%)* | **3.626** | **PASS (+4.374)** | 0.101 | 1.781 | 0.100 / 0.149 | 0.229 | — | — |
| **Branch A headless** (`consistent` `8846739`) | 4t | 0.28 | 1.757 *(6.5%)* | **2.468** | **PASS (+5.532)** | 0.097 | 1.135 | 0.090 / 0.144 | 0.223 | — | — |
| **Branch A served 8 seats** (`consistent` `8846739`) | 1t | 0.28 | 4.628 *(0.6%)* | **6.786** | **PASS (+1.214)** | 0.145 | 3.510 | 0.138 / 0.182 | 0.264 | 0.278 | 13.197 *(agents 6.548)* |
| **Branch A served 8 seats** (`consistent` `8846739`) | 2t | 0.29 | 2.975 *(0.6%)* | **4.084** | **PASS (+3.916)** | 0.099 | 1.821 | 0.100 / 0.150 | 0.264 | 0.271 | 10.500 *(agents 6.516)* |
| **Branch A served 8 seats** (`consistent` `8846739`) | 4t | 0.28 | 2.172 *(0.7%)* | **2.958** | **PASS (+5.042)** | 0.101 | 1.199 | 0.110 / 0.166 | 0.269 | 0.281 | 9.470 *(agents 6.583)* |
| **Branch B headless** (missile-only shapes) | 1t | 0.29 | 2.425 *(0.9%)* | **3.280** | **PASS (+4.720)** | 0.139 | 0.000 | 0.136 / 0.182 | 0.224 | — | — |
| **Branch B headless** (missile-only shapes) | 2t | 0.28 | 1.617 *(0.6%)* | **2.060** | **PASS (+5.940)** | 0.092 | 0.000 | 0.096 / 0.136 | 0.235 | — | — |
| **Branch B headless** (missile-only shapes) | 4t | 0.28 | 1.187 *(0.8%)* | **1.488** | **PASS (+6.512)** | 0.095 | 0.000 | 0.082 / 0.130 | 0.222 | — | — |
| **Branch B served 8 seats** (missile-only shapes) | 1t | 0.26 | 2.827 *(1.1%)* | **3.647** | **PASS (+4.353)** | 0.140 | 0.000 | 0.139 / 0.187 | 0.249 | 0.274 | 10.026 *(agents 6.346)* |
| **Branch B served 8 seats** (missile-only shapes) | 2t | 0.27 | 2.011 *(2.5%)* | **2.427** | **PASS (+5.573)** | 0.097 | 0.000 | 0.097 / 0.147 | 0.260 | 0.270 | 8.845 *(agents 6.329)* |
| **Branch B served 8 seats** (missile-only shapes) | 4t | 0.27 | 1.593 *(2.3%)* | **1.845** | **PASS (+6.155)** | 0.098 | 0.000 | 0.087 / 0.139 | 0.261 | 0.269 | 8.281 *(agents 6.361)* |

*(Timing scope note: `core/net/room.pmr:288–292` stops `sim_ns` immediately after `room.advance`, before `fights_for`, and `core/net/serve.pmr:471` records that value. The probe's served `sim_tick` follows the broader `bench/battle/seated.pmr:81–90` scope—`admit + advance + fight_encode`—making the `<= 8.0 ms` check strictly conservative relative to `room::sim_ns`. `agent_snap` and `missile_snap` time 7-seat 20 Hz snapshot encoding separately, and `host_total` sums all host work against the `33.3 ms` tick period.)*

### 2. Wire, Determinism & Brute-Force Oracle Verification

| Check | Pre-Stated Bound | Measured (`deb19.lan`, quiet `load_before <= 0.30`) | Verdict |
|---|---|---|---|
| Peak active-seat sustained upload (Branch A `26b-contact` adopted) | `<= 3.000 Mbit/s` | **`2.545 Mbit/s`** (agents `2.162`, fight `0.002`, missiles **`0.381`**) | **PASS** *(sustained volley)* |
| Peak active-seat sustained upload (Branch A `consistent`) | `<= 3.000 Mbit/s` | **`2.593 Mbit/s`** (agents `2.210`, fight `0.002`, missiles **`0.381`**) | **PASS** *(sustained volley)* |
| Peak active-seat sustained upload (Branch B) | `<= 3.000 Mbit/s` | **`2.344 Mbit/s`** (agents `1.962`, fight `0.003`, missiles **`0.379`**) | **PASS** *(sustained volley)* |
| Max framed datagram length | `<= 1,200 B` | **`1,200 B`** across every seat & mode | **PASS** |
| Unreachable seat (seat 7) missile/landed traffic & state | `0 B`, `O(1)` memory | **`0 B`** (`0.000 Mbit/s`); probe's 32-slot book `1,160 B/seat` + `24,576 B` ring *(production 16-slot design: `7,696 B/seat` logical field payload)* | **PASS** |
| `1t == 2t == 4t` bit-identical `world::digest` | Identical across 1t/2t/4t | All 6 groups (15/15 repeats each): adopted A headless `0x983e6621fb209c4d`, adopted A served `0x57532cbbe39928a5`, consistent A headless `0x24f300fd4607f2c8`, consistent A served `0xffecbacbaa28f3f9`, Branch B headless `0xd66451699db9e189`, Branch B served `0x9cd2d9cba0e1fc14` | **PASS** |
| Unculled brute-force solid oracle (4t, 30 ticks, `load_before = 0.27`) | `0` mismatches | Adopted `26b-contact`: **`checked = 12,693, mismatches = 0`**; `consistent`: **`checked = 12,705, mismatches = 0`** | **PASS** *(infantry targets)* |
| Non-zero shield stops (incl. at rest) & body hits | `> 0` both | Adopted A headless: `launched=10,127`, `avg_active=1,267.9`, `max_active=1,319`, **`shield_stops=588 (at_rest=360)`**, **`body_hits=3,700`**, `ground_hits=4,587`, `kills=89` *(raw physical `friendly_hits=2,544`, `horse_hits=0`; see untested gates below)* | **PASS** |

**Key takeaway:** Under strictly quiet conditions (`load_before <= 0.30` before every block), ballistic flight (`missile` `0.082–0.139 ms` p50 / `0.130–0.187 ms` p99, `resolve` `0.222–0.273 ms` p99) and 7-seat `KIND_MISSILES` encoding (`0.269–0.281 ms` p99 total, `0.379–0.381 Mbit/s`/seat sustained) are an order of magnitude smaller than existing melee and agent-snapshot costs. All 18 measured simulation blocks and both brute-force oracles passed their pre-stated disproving bounds—including **1-thread served Branch A** under the owner's adopted `26b-contact` rule (**`5.869 ms <= 8.0 ms`**, `+2.131 ms` headroom; 2t **`3.596 ms`**; 4t **`2.762 ms`**). Note that the throwaway probe measured the sustained-volley steady state with the earlier 32-slot codec (without the shared per-seat scheduler, synchronized 1,000-arrow burst, mounted targets, AI friendly-fire hold-off, or player rewind fast-forward); all six of those remain explicit verification gates in M3's implementation slices below.

---

## Risks, Scope Limits & Mandatory M3 Implementation Gates

- **What the throwaway probe measured vs. what remains an M3 implementation gate:**
  - *Measured by the probe:* 5,000-agent dense melee + 1,000-archer sustained volley CPU cost (`1t/2t/4t`, headless and 8-seat served) under adopted `26b-contact`, baseline `consistent`, and Branch B; steady-state sustained wire rate (`~556` arrows/s), 1,200 B framing, 0 B unreachable traffic; `1t == 2t == 4t` digests; and 30-tick unculled brute-force oracle parity on infantry targets (`0` mismatches).
  - *Untested by the probe — mandatory gates in M3 slices:*
    1. **M2 merge baseline drift (`pre-s-arrows-fly`):** Re-run the volley probe on M2's merged `main` before starting `s-arrows-fly`.
    2. **Delayed-worker runner liveness & runtime atomic ordering (`s-arrows-fly`):** Stress-test the generation-checked CAS `Runner.share_out` with deliberately delayed workers across alternating `0`, `1..64`, and `5,000` phases, and audit Pomar runtime `rt_atomic_*` memory-ordering guarantees.
    3. **Mounted targets in oracle & combat (`s-arrows-fly`, `s-archer-gates`):** Probe scenario had `horse_hits = 0`; add cavalry targets testing horse interception, rider orientation, and moving shields on horseback against the brute-force oracle.
    4. **Shared bandwidth scheduler, burst, reconnect, loss & ack convergence (`s-arrows-seen`, `s-archer-gates`):** Probe used the earlier 32-slot steady-state codec without the shared per-seat scheduler; verify 16-slot blocks + `(rev_epoch, published_rev)` + lost-ack duplicate re-ack + unknown-slot resync + shared scheduler (including non-snapshot `KIND_FIGHT` debiting and Tier-1 FIFO fairness) under synchronized 1,000-arrow bursts, empty-world save rollback (0 airborne missiles), epoch rollover (`65535 → 1`), reconnect catch-up, and 5% packet loss against `<= 3.000 Mbit/s`.
    5. **AI friendly-fire restraint & override binding/expiry (`s-archer-troops`, `s-archers-commanded`):** Probe had raw physical friendly hits (`2,358–2,841` across the 18 timing blocks, including adopted headless `2,544` and Branch B served `2,731`) demonstrating physical contact, NOT AI hold-off; test muzzle safety, corridor hold-off, `ShootFormation` override strictly scoped to `shoot_target` (never inherited by fallback targets), and automatic `shoot_override` expiry when the ordered target falls or changes.
    6. **Player bow lifecycle, prediction reconciliation & rewind fast-forward (`s-avatar-bow`):** Benchmark rewind linear-scan cost across 8 firing seats and test draw/cancel/swap/melee-lockout/takeover/saturation/corpse-interception/edited-save invariants plus all four `Verdict(Launched, missile_id)` arrival orders.
- **Multi-weapon visual poses (`s-arrows-seen`):** Bow draw/aim rigs and quiver meshes in `content/render/` are owner-judged art/look calls deferred to `s-arrows-seen` / `s-archer-playtest`.
- **Per-part armour coverage:** Summed armour (`D-SPIGKMVSQSTISJ23`) remains in force for arrows until a future gear-coverage slice lands.
