---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent2's lead
created: 2026-12-29
success_criteria:
  - Blows are decided by what the drawn weapon physically touches under D-ENMXGY6ZVKDLQPSP (shields raised or at rest block, any weapon in the way blocks, comrades stop blows with zero damage and no comrade on_block/react/AT_YOU, starts-inside at strike tick 0 when==0.0 blocks immediately, and unblocked head-on spear stops a horse per D-2YLXXFG42LOA5CWF)
  - In cramped conditions soldiers pick only content-marked vertical (cramped_ok) attacks while keeping horizontal slashes in open 1v1 duels, with fail-closed fallback for modded weapons
  - 2-DOF mounted contact frames, sound dynamic max_went_m broadphase bounds, and deterministic who tie-breaking prove 0 mismatches against un-pruned brute force and 1t==4t bit-identical world digests
  - Player blow rewind (tick-by-tick with 0 ms early-hit verdict and high-RTT parity), avatar contact re-evaluation at seen, Save v30 mid-strike roundtrip, and non-guard client stops pass with Protocol v26 unchanged
  - On deb19 bench:gate stays <= 8.0 ms p99 across battle-crush-1t, battle-crush-4t, and battle-coop-paced-1t, bench:net stays <= 3.0 Mbit/s, mise run check and save:resume pass, and owner approves feel/balance on a drive-calls dert sheet before enabling live contact hits on main
---

# slice/s-contact-hits

## Purpose
Decide melee blows by what the drawn weapon physically touches under D-ENMXGY6ZVKDLQPSP, with cramped vertical attack choice, 2-DOF mounted contact frames, player rewind, Save v30 persistence, and owner-reviewed feel/balance before enabling live contact hits on `main`.

## Scope
In:
- 2-DOF mounted `Form.seat` + `horse_stills` split, tight per-tick `span_far_m`, `overlaps_start` start-of-tick `-went` fix, `sooner` deterministic `who` tie-break
- Content-driven cramped vertical (`cramped_ok`) blow selection and cramped clearance geometry in `melee.json`, `melee.pmr`, `sim.pmr`, and `dev/fit_arms/check.pmr`
- Parallel `strikes::stand` (with dynamic `max_went_m`) and `strikes::strike`, `World` scratch + Save v30 (`landed`, `spent`)
- Feature-flagged (`contact_hits: false` through Tasks 1–6) `sim::touch_lands` resolution under all 4 D-ENMXGY6ZVKDLQPSP rules, `foresee_stops`, and `D-2YLXXFG42LOA5CWF` horse stops
- `rewind::History` (`pose`, `active_slot`), tick-by-tick `fight::judge_blows` (`Pending.next_tick`), `fight::judge_strikes` (`Strike.strike_tick`), `snapshot.pmr:305` enemy-only `AT_YOU` guard (Protocol v26 unchanged)
- Client non-guard stop rendering (`client/stops.pmr`, `client/served.pmr`, `client/pose.pmr`) preserving `client/parry.pmr`
- Task 7 enablement (`contact_hits: true`, tuned `cramped` radii), `bench:trials`, `deb19` `bench:gate`, `bench:net`, and owner `dert` review sheet before merging

Out:
- `B-3KDWCCLV7T4LXUMF` (pitch-aiming player melee blows toward crosshair) — separate follow-up after `5m`
- Protocol version bumps (stays Protocol v26; 32-bucket AI snapshot facing widening deferred pending Task 7 measurement)
- Live contact hits on `main` prior to owner feel/balance approval on `drive-calls/`

## Context & constraints
- Follows settled owner decision `D-ENMXGY6ZVKDLQPSP` (Dec 27), overriding Dec 26 `DESIGN.md` draft (`past`/`leave` eliminated completely).
- Respects `D-FGZVB444O5T66XOK`, `D-2SOAG5C5F64A75TA`, `D-2YLXXFG42LOA5CWF`, `D-IXVTAKKSGLMVXCRF`, `D-Y2CTB5SOQUWWXMAL`, `L-SAG26UYNULBIZRSI`, `L-LNF2X3KW4YE4BRXH`, `L-ZPB5TZC75DOF45ZE`, `L-UIQMKCKPG6YEG36L`, `L-PYHS3RO4WOLFFFI2`, and `L-YIIHWFQG5A7WSGL2`.
- Tasks 1–6 keep `contact_hits: false` and `cramped.side_m: 0.0` so `net:hash` and `bench:trials` stay bit-identical until Task 7.
- Architecture and measurement plan: the shelf's `m2-drive-handoff/s-contact-hits-plan-REPORT.md`. It speaks of Save v30; the contact state is in v31. It speaks of protocol v26; other work has moved it to 28 since, and contact needs no change of the wire.


## Next


## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
