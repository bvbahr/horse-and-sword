# Plan — Layer 1: Individual Combat Soldier Brains (`slice/s-soldier-brains`)

> Every execution step is structured as an independently green commit (`mise exec -- pomar fmt && mise run check` with 0 warnings).

## Steps

- [x] **Step 0 — Design Draft, Astra 6.3 (`high`) Review & Revisions (`phase: initialize`)**:
  - Drafted `STATE.md`, `DESIGN.md`, `PLAN.md`.
  - Ran read-only Astra 6.3 (`high`) review, archived permanently on the dert shelf (`soldier-brains/design-review-astra.md`), and incorporated all C1–C6, H1–H9, and Medium findings.
  - Published dert owner review sheet (`soldier-brains/soldier-brains-design.ask.json`), committed `initialize` docs, received BR's confirmation on all 6 recommended `(a)` options, marked sheet `applied`, and entered `phase: execute`.

- [x] **Step 1 — `core/battle/brain.pmr`, `brains.json`, `units.json` Binding & Pure `melee.pmr` Helpers** *(green commit)*:
  - Create `core/battle/brain.pmr` (zero `world` dependency): `BrainStyle`, `ChargeSpec`, `BrainProfile`, `SkillMod`, `NEUTRAL_SKILL`, pure effective-chance/timing resolvers, fail-closed JSON parser & cross-field validation (including tick-width bounds, zero-cadence check, `ShockCavalry` mount check, and `without-shield` compatibility).
  - Add `mounted_swing_drive_share`, `melee::pick_weighted`, zero-trig `melee::turn_toward`, and explicit-chance `reads_with` / `reads_change_with` helpers to `core/battle/melee.pmr` (keeping legacy `melee.json` fields temporarily until Step 2 migrates callers atomically).
  - Wire `brains.json` loading/hashing into `core/battle/content.pmr`, add `"brain"` to `Troop` and `content/battle/units.json`, update `world::retune` to reject troop brain rebinds and keep `brains` restart-only (`dev/battle/reload_test.pmr`).
  - Create `content/battle/brains.json` and update all testdata folders (`core/net/testdata/battle`, `core/net/testdata/sideways`) and inline unit JSON fixtures (`content_test.pmr`, `room_test.pmr`, `bench/trials/blows_test.pmr`).
  - Add `core/battle/brain_test.pmr` covering fail-closed schema validation, `SkillMod` neutral/scaled composition, `pick_weighted`, and zero-trig `turn_toward`.

- [x] **Step 2 — World State, `world::digest`, Save v20 (`content_changed`) & Single-Source Judgment Migration** *(green commit)*:
  - Add persisted arrays (`riposte_left: u16`, `feint_hold: u16`, `drawn_foe: int`, `drawn_guard: i8`, `charge_phase: u8`, `charge_timer: u16`, `charge_dir: u8`, `charge_stuck: u8`) and transient steer intents (`want_guard: i8`, `cock_started: bool`, `swing_from_cock: bool`, `swing_changed: bool`) to `core/battle/world.pmr`; clear on `clear_combat` and on death; add `world::brain_of`, `world::skill_for`, and update `world::digest` to hash all 8 persisted arrays + `troop.brain`.
  - Bump `core/save/header.pmr` `VERSION` to `20`; pass `content_changed: bool` from `header::get` into `battle::get_world` on BOTH `battle::restore` and `host::restore`; enforce structural invariants always, strict bounds when `not content_changed`, and safe normalization + associated threat cleanup when `content_changed`.
  - Route `sim.pmr` (`defend_*`, `take_up`, `lower_guards`, `seek` strike picking) and `core/net/fight.pmr` (`guard_hold_ticks`) through per-brain profiles + `world::skill_for`, and atomically remove the 5 legacy AI judgment keys from `melee.json` / `melee.pmr` (per Owner Call #5), updating `melee_test.pmr`, `core/battle/fixture/melee.json`, `sim_test.pmr`, `runner_test.pmr`, and `room_test.pmr` (leaving `content/net/scenarios/melee.json`'s separate bot `guard_hold_ms` intact).
  - Add Save v20 round-trip, corruption-rejection, `EditedContent` normalization, and per-field `world::digest` sensitivity tests in `core/save/battle_test.pmr`, `core/save/host_test.pmr`, and `core/battle/world_test.pmr`.

- [x] **Step 3 — Proactive Ready Guard, Post-Block Riposte, Threat-Aware Targeting & Zero-Trig Foot Turning** *(green commit)*:
  - Implement race-free `want_guard` steer intent and `commit_want_guards` in serial `sim::resolve` (after impacts & `lower_guards`, before `read_wind_ups`) plus Fix H5 in `take_up` (`prev_land < 0` commits same-aim ready-to-reactive guards).
  - Implement shared `sim::on_block(mut w, victim, impact_tick)` called from BOTH `sim::resolve` (AI-vs-AI blocks) and `core/net/fight.pmr` `judge_blows` (player-vs-AI blocks with historical ownership check & elapsed latency deduction), checking `riposte_left > 0` before decrementing in `steer`.
  - Implement `best_enemy_in` (preserving hard eligibility disks and squared-distance fast path, keeping `nearest_enemy_in` for `face_at_foe`) + immediate self-defense retarget when hit in melee while target is out of reach.
  - Apply zero-trig `melee::turn_toward` using precomputed `foot_turn_cos/sin` (free & guarded) on unmounted AI facing updates.
  - Add unit tests in `core/battle/brain_test.pmr` and `core/net/room_test.pmr` proving ready-guard timing/commitment/`stance_share`, AI-vs-AI and player-vs-AI ripostes, spear anti-cavalry & threat-attacker scoring, and measured flanking vulnerability window.

- [x] **Step 4 — AI Cocking & Feinting (Exact One-Throw Parity + Client Hygiene)** *(green commit — confirmed `full-shared-feints`)*:
  - Update `watches` to reject `w.cocked[victim] > 0` (mutual exclusion across AI and player-originated `fight::hear`).
  - Implement AI cock entry (clearing `stopped`/`victim`), hold countdown, cancellation cleanup, and release (`max(wind_up - held, release)`, release-time cooldown, `swing_from_cock`/`swing_changed`) in `sim::seek`.
  - Implement `threat_expired` release preservation (`not w.swing_from_cock[cur_attacker]`) and exact `D-BO75YJHZJRGPGLYU` one-throw resolution in `resolve::read_wind_ups` (`drawn_foe`/`drawn_guard` covering unchanged, switched, unread, cancelled, and superseded cocks).
  - Update `client/served.pmr` (`lock_combat` adds `or state.cocked`; `fight_of` resets `motion.drawn`/`motion.floor` on cock -> idle/guard cancellation and handover), `core/net/fight.pmr:603` (`w.cocked == 0` guard on delayed verdicts), and `bench/net/melee_run.pmr:365` (detect newly started shortened feint swings).
  - Add unit & integration tests covering all 5 cock outcomes (unchanged, switched, unread, cancelled, superseded), 35% single-throw rate verification, mutual exclusion, `stance_share`, client cancellation state reset, and Save v20 mid-cock round-trip.

- [x] **Step 5 — Mounted Wind-Up Parity & 2D Cavalry Charge–Pass–Wheel Cycle** *(green commit)*:
  - Implement idempotent `mounted_swing_drive_share` cap identically across `sim.pmr` (player + AI), `client/served.pmr` (`stands()`, `stance()`), and `client/avatar.pmr` (`field_steer` with `floor(most * STEER_FULL)` quantization cap + `AT_EASE` update).
  - Implement mounted-only moving-release projection in `core/net/fight.pmr` `judge_blows` (preserving foot path untouched, checking `oldest()` availability, ownership/embodiment fence, and post-projection `trust_m` bound) + `foe_ahead_led` mounted player telegraph parity.
  - Implement `ShockCavalry` `Ride -> Charge -> BreakOff -> Melee` state machine in `sim::seek` with first-pass `Advance` lead acquisition, 2D kinematic impact prediction matching `falls_on`, sweeping lateral `BreakOff` wheel clamped to Formation `eff_leash`, pinned `Melee` fallback, and strict `Hold`/`March` preemption.
  - Add tests covering fractional mounted drive (`0.0`, `0.5`, `1.0`, diagonal, partial analog, reconciliation, handover), mounted rewind landing projection, first-pass hit under shipped Formation directives, second consecutive charge cycle, all-riders-break-off-together leash collapse, pinned melee fallback, and Formation Hold/March preemption.

- [x] **Step 6 — Determinism, `deb15.lan` Perf/Bandwidth/Latency Gates, Balance Trials & Visual Evidence**:
  - Run `mise exec -- pomar fmt` and `mise run check` (0 warnings).
  - Verify `1t == 4t` `world::digest` and mid-battle Save v20 save-resume parity across `crush_1k`, `coop`, `four_tiers`, `tactical_flank`, `spar`, and `spar_bare` (including active feint/riposte/charge checkpoints) AND run `bench/net-hash` (`eight`, `five`, `melee`) and `bench/save-resume` (`coop`).
  - Build release binaries locally, copy artifacts to `ssh deb15.lan`, and measure vs `main` (`6f8b5d0`) baseline:
    - `content/bench/benches.json` gates: **`battle-crush-1t` (`p99_ms <= 8.0`)**, **`battle-crush-4t` (`p99_ms <= 8.0`)**, **`battle-coop-paced-1t` (`p99_ms <= 8.0`)**, plus snapshot bandwidth & melee telegraph latency (`bench/net`).
    - Full `mise run bench:trials` before/after comparison across all 6 trials (`retainers-levies`, `levies-rabble`, `guards-retainers`, `without-shield`, `pace-four-tiers`, `pace-coop`).
  - Capture dert visual evidence (`four_tiers`, cavalry charge-pass-wheel in `tactical_flank`/`coop`, `spar`/`spar_bare` duels) and publish on the dert shelf.

- [x] **Step 7 — Code Review & PR Readiness**:
  - Ran Astra 6.3 (`high`) code reviews #1–#4 (`code-review-astra.md`, `code-review-astra-2.md`, `code-review-astra-3.md`, `code-review-astra-4.md` on the dert shelf), remediated every Critical, High, and Medium finding (including Review #4 `N3` rapid-handover queue-eviction compatibility), verified `mise run check` (`369/369`, 0 warnings) and `mise run check:traps` (`217/217`), pushed branch, and opened PR against `main`.

## Children
None (single cohesive slice).

## Verification
1. **Unit & integration suite (`mise run check`)**:
   - `core/battle/brain_test.pmr`, `content_test.pmr`, `melee_test.pmr`, `world_test.pmr`, `sim_test.pmr`, `runner_test.pmr`, `dev/battle/reload_test.pmr`.
   - `core/net/room_test.pmr`, `snapshot_test.pmr`, `client/served_test.pmr`, `client/avatar_test.pmr`.
   - `core/save/battle_test.pmr`, `core/save/host_test.pmr`.
   - `bench/trials/blows_test.pmr`.
2. **Determinism & save-resume**:
   - Battle-level `1t == 4t` + mid-battle Save v20 `world::digest` parity across `crush_1k`, `coop`, `four_tiers`, `tactical_flank`, `spar`, `spar_bare` (with active feints/ripostes/cavalry charges).
   - Net-level `bench/net-hash` (`eight`, `five`, `melee`) and `bench/save-resume` (`coop`).
3. **Quiet-host measurements (`ssh deb15.lan`)**:
   - Gated `p99_ms <= 8.0` on `battle-crush-1t`, `battle-crush-4t`, `battle-coop-paced-1t`, plus RAM delta, Save v20 size/time, snapshot bandwidth, and melee latency vs `main` (`6f8b5d0`).
   - Full `bench:trials` before/after table.
4. **Visual & feel verification**:
   - Dert shots/clips of `four_tiers`, cavalry charge-pass-wheel, and `spar`/`spar_bare` duels.
