# Plan — Fluid Formations & Heading-Oscillation Fix (`U-5PA6LHS64TD3CQEX`)

## Steps

### Phase 0: Alignment & Setup
- [x] Empirically reproduce `B-LYGJ6CQ735NQJDZE` heading oscillation across shipped scenarios (`army_personas`, `coop`, `tactical_flank`, `army_asymmetric`) and confirm exact mathematical root cause
- [x] Confirm 5 design calls with owner (`1:a, 2:a, 3:a, 4:a, 5:a`)
- [x] Run Astra 6.3 `high` design + plan review, archive on dert, incorporate all C1–C2 / H1–H10 / M1–M6 findings, and move `U-5PA6LHS64TD3CQEX` to `execute`

### Phase 1: Fix Dual-Threat Heading Oscillation (`B-LYGJ6CQ735NQJDZE`)
- [x] Add heading-independent `geometry::threat_distance` (`max(0, centroid_dist - sqrt(enemy.half_w * enemy.half_d))`) and unit tests in `core/battle/geometry.pmr`
- [x] Update Layer 2 (`core/battle/company.pmr`): separate physical proximity gate (`frontage_clearance`) from `threat_distance` ranking (filter `Hold` candidates by `wheel_threat_enter_m` first, require anchor-corroborated margin for deep columns), plus joint angular+translation wheel budget for moderate turns (`25–60°`)
- [x] Update Layer 3 (`core/battle/ai.pmr`): preserve `body_nearest_enemy`/`body_nearest_clear` for physical gates, add directional `threat_dist_cache` + `threat_nearest_enemy`, fix `urgent_flank` hysteresis in `engage_sector_retarget_target`, and audit `evaluate_screen_retention`, `compute_screen_order`, `compute_reinforce_order`, EngageSector retention/invalidation, and fallback reassignment
- [x] Add deterministic regression tests in `core/battle/company_test.pmr` and `core/battle/ai_test.pmr` (two wide wheeling lines, asymmetric surviving wings, simultaneous two-sided retargeting, moderate-angle closing progress, and `army_personas` `east-spear-south` + `coop` `west-5`/`east-5` oscillation elimination); re-run 2,700-tick scratch probe to verify zero oscillation

### Phase 2: Dynamic Formation Dimensions, Atomic Orders, Wire v18, AI Prospective Footprints & Save v18
- [x] Extend `content/battle/companies.json`, `content/battle/ai.json`, and `core/battle/content.pmr` with validated data-driven Fluid Formation tuning (`min_columns`, `max_width_m`, `reshape_step_share`, `lateral_*`, `compact_min_ranks`, `recenter_max_m`, `wrap_*`, `clash_lock_share`, `wheel_stop_angle_deg`, and AI tactical width keys); update `content_test.pmr`
- [x] Add authoritative `columns`, `ordered_columns`, `min_compact_ranks` (complete-rank floor), `march_mode`, `has_target_facing`, `target_facing` (+ non-persisted derived directives `shifting`, `any_contact`, `wrap_active`, `wrap_enemy`, `wrap_box`, `wrap_contact_x/y`, `wrap_leash_m`, `withdrawing`) to `world::Formation`, update `SlotCoord.of`, replace mutable-width reads (`company.pmr`, `sim.pmr`, `bench/battle/workload.pmr`), size `compaction_next` & reshape scratch to `max_member_count`, and update `world::digest` & `world_test.pmr`
- [x] Implement shared `clamp_columns`, deterministic `repack_formation` (unique live player reservation), and extend `orders::Aim` (`March { x, y, columns, has_facing, facing }`, `Hold { columns }`, `Engage { target, columns }`, `Reshape { delta }`)
- [x] Bump `core/save/header.pmr` (`VERSION = 18`) and update `core/save/battle.pmr`, `battle_test.pmr`, `host_test.pmr`: preserve structural `shape_columns` check + serialize runtime dimensions separately with fail-closed validation and rebuild slot coords before AI restore
- [x] Bump `core/net/handshake.pmr` (`VERSION = 18`), share `uplink::put_order`/`get_order` between `uplink.pmr` and `lockstep.pmr`, add `OrderKind.FormMarch` (explicit `FLAG_HAS_FACING`) & `OrderKind.Reshape`, update `session.pmr` & bench/test constructors (`bench/net/`, `bench/net-hash/`, `bench/save-resume/`, `core/net/room_test.pmr`), and add mixed/malformed/truncated wire tests
- [x] Update `core/battle/ai.pmr` & `ai_test.pmr`: live + `prospective_footprint` helper, mode-aware B3 stall detection, explicit intended facing on tactical March legs, full-order deduplication in `emit_order`, corridor narrowing on `FlankStage`/`ScreenFlank`, atomic width restoration on `FlankStrike`/`HoldLine`/`FrontLine`, and poisoned-transient test coverage for all new derived fields

### Phase 3: Turn-in-Place Lateral Shift
- [ ] Latch `MarchMode.Lateral` vs `MarchMode.Wheel` on `orders::apply(March)` using profile distance/width/turn bounds
- [ ] Implement lateral shift kinematics in `core/battle/company.pmr` (travel-aligned cohesion lag, zero bearing slowdown, facing preservation or gentle explicit-facing align, arrival-only facing alignment for `Wheel`, safe zero-distance guard)
- [ ] Update `core/battle/sim.pmr` so foot soldiers turn in place toward velocity above `lateral_face_speed_m` during `formation.shifting` and restore `formation.dir` on settle (preserving `HorseHeading` for mounted riders)
- [ ] Add deterministic unit tests in `core/battle/company_test.pmr` and `core/battle/sim_test.pmr` (short lateral shift, boundary just below/above distance and 45° thresholds, long wheel + arrival facing, obstruction stop, mounted pivoting)

### Phase 4: Cross-File Casualty Gap Compaction
- [ ] Run `compact_formation` at the start of `company::step` before Pass 1 motion snapshot so snapshot & slots strictly agree
- [ ] Implement O(M) indexed cross-file hollow-file refilling (from nearest uncommitted rear ranks, never pulling active front duelists) and duel-preserving column contraction below `eff_min_ranks` with bounded AI-only lateral anchor recentering (excluded on active `March` and anchored `Hold`) and unique live player slot reservation
- [ ] Update `levy_mob` `close_ranks_s` (if enabled) and `company_test.pmr` assertions; add unit tests covering flank wipeout fill, uniform casualty contraction, 51-in-50 thin-line preservation, player slot safety, anchored `Hold` stability, and Save/Resume parity mid-compaction

### Phase 5: Rome TW–Style Full-Formation Contact Wrap & Clean Withdrawal
- [ ] Add `any_contact`, per-enemy contact counts, deterministic `wrap_enemy` selection (with hysteresis), and `(wrap_contact_x, wrap_contact_y)` centroid in `company.pmr` Pass 1 while preserving directional `front_contact` for `front_lead` and `in_clash`
- [ ] Implement coherent partial-contact engagement entry/exit, graduated `clash_lock_share` soft hinging/press, `Hold` local wrap (including `wheel_on_hold = false`), and clean `withdrawing` directive on `March`
- [ ] Add O(1) `geometry::nearest_point_on_box` + local-frame `Point.wrap_flow_point` (with inside/degenerate fallback to `wrap_contact_x/y` and single slot-centered leash clamp) and explicit withdrawal policy (honor active wind-up, re-evaluate targets on new posture leash, movement priority for returning stragglers) in `core/battle/sim.pmr`
- [ ] Add deterministic integration tests in `core/battle/company_test.pmr` and `core/battle/sim_test.pmr`: corner-only contact melee participation (unique fighters entering reach, winding up, landing blows), `professional_line` vs `levy_mob` vs `cavalry_wing` discipline, `Hold` local wrap bounds, `wrap -> March away` withdrawal, `wrap -> Hold` retraction, and `test_flank_and_rear_contact_do_not_lock_heading_or_advance_front_lead` preservation

### Phase 6: Player Hold-and-Drag UX, `[`/`]` Keys & Grounded Preview Marks
- [ ] Add `narrow_formation` (`[`) and `widen_formation` (`]`) bindings to `content/render/controls.json` AND `content/render/card.json` (plus updated `march` row)
- [ ] Implement persistent `DragState` gesture machine in `client/controls.pmr`, `client/command.pmr`, `client/main.pmr`, and `client/served.pmr` (tap vs drag, `(dy, -dx)` away-facing normal, front-rank anchor center, cancellation on Esc/`focus_lost`/UI/selection/camera/disconnect, invalid start/release refusal, crosshair + freed cursor support, shape metadata & `marks_most` capacity)
- [ ] Add minimal grounded frontage/depth/facing preview pegs in `client/marks.pmr` and `content/render/marks.json` (`D-L4D3JETRYKL32WPX`)
- [ ] Add client unit tests covering drag facing across all 4 cardinal cameras + reversed drags, tap-vs-drag threshold, cancellation/sky refusal, and controls-card loading

### Phase 7: Full Verification, Benchmarks, Visuals, Implementation Review & PR
- [ ] Re-run 2,700-tick oscillation probe after all behavioral changes; inspect trajectories before refreshing `bench/sim-checkpoints.json` via `.github/scripts/record-sim-digests.sh`; verify full `mise run check` (`0 warnings`, all tests green)
- [ ] Extend `bench/net-hash`, `bench/save-resume`, and `runner_test.pmr` to exercise `FormMarch`, `Reshape`, lateral travel, arrival rotation, partial contact, active wind-up, compaction, and wrap withdrawal
- [ ] Run paired `deb15.lan` verification: `net-hash` (1t == 4t bit-identical), `save-resume` (Save v18 1t & 4t byte-identical), `bench-battle` tick budgets across all 7 workloads + wrap/reshape/edge-compaction stress check, and `bench:trials` balance sanity
- [ ] Run `mise run smoke` on `gpc21` and capture visual verification screenshots on dert shelf (`/opt/coding/share/horse-and-sword/fluid-formations/`, committed & pushed)
- [ ] Run focused Astra 6.3 (`high`) implementation review on branch diff, fix any high/medium findings, re-verify, clean up all scratch/remote/herder artifacts, push `fluid-formations`, and open PR

## Children
None (single cohesive slice; mechanical `company` -> `formation` rename remains separate in `B-ANLBFXKR73JX2DYI`).

## Verification
- **Oscillation (`B-LYGJ6CQ735NQJDZE`)**: Deterministic unit tests (Layer 2 + Layer 3, including two wheeling wide lines & deep columns) + 2,700-tick probe across `army_personas`, `coop`, `tactical_flank`, `army_asymmetric` verifying zero oscillation AND steady forward closing progress.
- **Reshaping & Protocol/Save v18**: Unit tests for atomic `Aim.March`/`Hold`/`Engage`/`Reshape`, Wire v18 mixed/malformed/truncated round-trips, Save v18 structural + runtime round-trips, player drag facing across all 4 headings, and AI prospective footprint corridor narrowing + line matching.
- **Lateral shift**: Unit tests proving short sideways move translates directly without full wheel, foot soldiers face velocity in transit and restore formation facing on settle, mounted horses obey `HorseHeading`, and AI B3 detects blocked lateral stalls.
- **Gap compaction**: Unit tests proving hollow flank wipeouts refill O(M) without pulling active duelists, 51-in-50 thin lines stay uncontracted, reduced formations contract cleanly with bounded AI-only recentering (excluding March/Hold) and unique live player slot safety.
- **Full-contact wrap & withdrawal**: Integration tests staging corner-only contact measuring unique soldiers entering reach / winding up / landing blows across profiles, `Hold` local wrap bounds, and clean `wrap -> March away` & `wrap -> Hold` disengagement.
- **Determinism, Save/Resume & Performance**: `mise run check` clean, `net-hash` 1t == 4t bit-identical, `save-resume` v18 byte-identical at 1t & 4t across mid-shift/mid-compaction/mid-wrap cuts, `deb15.lan` tick budgets intact (`crush` untouched, `bench`/`coop` within budget).
