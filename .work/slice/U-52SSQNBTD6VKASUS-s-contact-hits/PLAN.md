# Plan

## Steps
- [ ] Task 2 (`U-YWKMMSPIF7OPNNX2`, `task/cramped-vertical-choice`): content-driven `cramped_ok` + `cramped.{side_m, front_m, back_m}` (default `0.0`), sound `is_cramped` helper, all 4 blow-pick sites + cocked-horizontal switch-on-cramped + `dev/fit_arms/check.pmr` parity (starts first; zero overlap with `5h` Task A)
- [ ] Task 1 (`contact-2dof-and-bounds`): 2-DOF mounted `Form.seat` + `horse_stills` split, tight per-tick `span_far_m`, `overlaps_start` `-went` fix, `sooner` `who` tie-break, 0-mismatch brute-force proofs (starts after `U-J7OXDCCCCLESUOEM` merges)
- [ ] Task 3 (`strikes-and-world-state`): `core/battle/strikes.pmr`, `World` scratch + Save v30 (`landed`, `spent`), `Phase.Stand` (with dynamic `max_went_m`) and `Phase.Strike` in `runner.pmr` / `session.pmr`
- [ ] Task 4 (`sim-contact-resolution`): `contact_hits: false` flag, `touch_lands` under all 4 `D-ENMXGY6ZVKDLQPSP` rules, `foresee_stops`, 1t==4t and Save v30 proofs
- [ ] Task 5 (`player-rewind-contact`): `rewind::History` (`pose`, `active_slot`), tick-by-tick `fight::judge_blows` (`Pending.next_tick`), `fight::judge_strikes` (`Strike.strike_tick`), `snapshot.pmr:305` enemy-only `AT_YOU` guard
- [ ] Task 6 (`client-non-guard-stops`): non-guard contact stops in `client/{stops, served, pose}.pmr`, preserving `client/parry.pmr` (after `5h` Task A and `5n` Step 2 land)
- [ ] Task 7 (`contact-hits-enable-and-trials`): enable `contact_hits: true` + tuned `cramped` radii, run `bench:trials`, `deb19` `bench:gate`, `bench:net`, `net:hash`, and post an independently reviewed `dert` sheet under `drive-calls/` for owner approval before merge

## Children
- `U-YWKMMSPIF7OPNNX2` `task/cramped-vertical-choice` [execute]

## Verification
- Criterion 1 (D-ENMXGY6ZVKDLQPSP physical contact & D-2YLXXFG42LOA5CWF horse stop): proven by Tasks 3, 4, 5 unit/integration tests and Task 7 `bench:trials`.
- Criterion 2 (cramped vertical choice): proven by Task 2 (`U-YWKMMSPIF7OPNNX2`) unit/sim proofs and `net:hash` neutral parity.
- Criterion 3 (2-DOF bounds, dynamic `max_went_m`, determinism): proven by Tasks 1, 3, 4 brute-force 0-mismatch tests and 1t==4t digest proofs.
- Criterion 4 (player rewind, avatar re-evaluation, Save v30, non-guard client stops, Protocol v26): proven by Tasks 5 & 6 tests and `mise run save:resume`.
- Criterion 5 (`deb19` `<= 8.0 ms` p99, `bench:net <= 3.0 Mbit/s`, `mise run check`, owner approval): proven by Task 7 measurements and owner `dert` sheet sign-off.
