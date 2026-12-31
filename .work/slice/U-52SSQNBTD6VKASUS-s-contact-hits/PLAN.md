# Plan

## Steps
- [x] Task 2 (`U-YWKMMSPIF7OPNNX2`, `task/cramped-vertical-choice`): content-driven `cramped_ok` + `cramped.{side_m, front_m, back_m}` (default `0.0`), sound `is_cramped` helper, all 4 blow-pick sites + cocked-horizontal switch-on-cramped + `dev/fit_arms/check.pmr` parity (merged `ce18a69b`)
- [x] Task 1 (`U-D6JK4RE7QGT5V6NY`, `task/contact-2dof-and-bounds`): 2-DOF mounted `Form.seat` + `stills`/`moveds` split, tight per-span `Span.far_m`, `overlaps_start` `-went` fix, `sooner` `who` tie-break, same-origin `client/pose_test.pmr` proofs, 0-mismatch brute-force proofs (merged `b2f2f3f4`)
- [x] Task 3a (`U-ABGZPVLRYKNDBM25`, `task/strikes-and-runner`, merged `46cf04f8`): `contact_hits: false` flag, `World` contact state & lifecycle, `core/battle/strikes.pmr`, and race-free generation-checked `Phase.Stand` (with dynamic `max_went_m`) and `Phase.Strike` in `runner.pmr` / `core/net/session.pmr` / `bench/battle/main.pmr`
- [x] Task 3b (`U-LNAQXX26NWDSTRH3`, `task/contact-save-v31`, merged `17c60a10`): strict 1-byte bool codec (`core/bytes.pmr`), Save v31 (`landed` + `spent`, +2 B/agent = 131 B/agent exact), `SameContent` `can_hold_spent` validation, and no-rearming `EditedContent` reconciliation + post-restore sweep regression
- [x] Task 4 (`U-SMJ4P22EVVZE2PMN`, `task/sim-contact-resolution`): soldiers' blows land by contact under all 4 `D-ENMXGY6ZVKDLQPSP` rules, 1t==4t and save proofs (merged `59ba55fa`)
- [x] Rule for a blow that starts inside a comrade: it is blocked, as decided and as `core/battle/strikes.pmr` on main has it (the owner, 2026-12-30, on the shelf's `drive-calls/2026-12-30-contact-in-a-crush/`, knowing that 81 of 5000 then die in the 20 s crush against 1194 today). No code change
- [x] Task 5 (`U-S7CIYEA4G35ZRLLO`, `task/player-rewind-contact`, merged `f428c486`): `rewind::History` (`pose`, `active_slot`), tick-by-tick `fight::judge_blows` (`Pending.next_tick`), `fight::judge_strikes` (`Strike.strike_tick`), enemy-only `AT_YOU` guard in `core/net/snapshot.pmr` (`host.struck`); tests that `stopped` is set for a blow left to the host, and that a striker whose drawn weapon is not in slot 0 deals and tells of the right one
- [x] Task 6 (`U-2NEBK3IGDBHIVDC3`, `client-non-guard-stops`, merged `9b9ac6e6`): non-guard contact stops in `client/{stops, served, pose}.pmr`, preserving `client/parry.pmr` (after `5h` Task A and `5n` Step 2 land)
- [x] Task 7a (`U-KITSXOCYJXDH3JOO`, `thrusts-that-fit`, merged `7285d300`): make the cramped choice keep to the rule's "thrusts that fit the space": in the crush 21,546 of 22,966 thrusts start inside a comrade, who stands where the drawn-back hand goes, and are blocked, while 3,909 of 19,040 overheads hit; measured in the crush and the battle
- [ ] Task 7b (`U-AVSPG63QZWPSWJMM`, `contact-seen-and-counted`): the mend and the tests below; hits counted by touch in `bench/battle/{main,workload}.pmr` (they read `w.blow`); `client/observer.pmr` runs `strikes::stand` and `strikes::strike` and takes its hits from the touch (nobody is hurt there until then, and two of its tests fail with the flag on)
- [ ] Task 7c (`U-MXSDZ3K3MW5UVCQC`, `contact-hits-enable-and-trials`), after both: enable `contact_hits: true` + tuned `cramped` radii, run `bench:trials`, `deb19` `bench:gate`, `bench:net`, `net:hash`, and post an independently reviewed `dert` sheet under `drive-calls/` for owner approval before merge

### Known before Task 7
Found while Task 5 was built and reviewed, each to be weighed or shown to the owner before `contact_hits` goes on:
- Within about 1.6 m every thrust starts inside the foe and is blocked at once, and a player hears nothing of a soldier's blow that starts inside them (the owner's to say).
- Blades that pass through the player on their screen with nothing told, since the battle never had them touch: 9 beside 44 told at 100 ms, 24 beside 38 at 200 ms, all in the player's favour.
- A player who lies about their place within the allowed 1 m hurts with 26 of 76 staged sword blows, against 10 honest ones. Main has the same limits.
- A blow the player parried on their own screen can go on in the battle to somebody behind them: at most 0, 1, 5 and 1 blows at 1, 3, 5 and 6 ticks of delay, beside 83 to 104 told.
- To mend first, found by the review of Task 6 (contact on only): the player's screen meets one who fell on the move where they were last told to stand, one or two ticks back, since a snapshot sends the fallen there (`rest_x` in `core/net/snapshot.pmr`). A rider at a gallop is 0.25 to 0.5 m off, and 5 of 504 staged blows end otherwise than the host rules. The mend is in `next_near` and `drawn_by` of `client/served.pmr`: carry the fallen on by their last motion, and leave out a later state in which they are dead; all 504 agree then. Diff: `gpc21:/scratch/agent2/horse-and-sword/U-2NEBK3IGDBHIVDC3-review1/mend-fallen.diff`.
- Tests to add with it, since these breakages go unseen: the fallen placed a tick back; a fallen rider's horse facing east; others only carried on by their speed and never placed between two states; no limit on carrying on past the last state (one scene with a rider who falls while changing speed shows the most of them); the avatar's halt and speed taken from the state and not from the prediction; a ruling of "not stopped" that moves a stop which stays drawn (`client/stops.pmr`).
- Seen in Task 6's films, for the owner's sheet: a blow begun inside a comrade looks like one given up, and is the most common stop in a crush; outside first person a stop has no sign; a sleeve fills the view after a flick of 90 degrees, an arm at 170; the blade jumps when a ruling of "not stopped" comes in the frame of the landing.
- Found by Task 7c (`U-MXSDZ3K3MW5UVCQC`): with contact on, the low guard lets most low thrusts of a spear or a lance through above the shield, and a rider's high guard stops no spear from the ground. To mend before any film or pace figure; a new pose is the owner's to see.

## Children
- `U-ABGZPVLRYKNDBM25` (`task/strikes-and-runner`) — closed, merged `46cf04f8`
- `U-LNAQXX26NWDSTRH3` (`task/contact-save-v31`) — closed, merged `17c60a10`
- `U-S7CIYEA4G35ZRLLO` (`task/player-rewind-contact`) — closed, merged `f428c486`
- `U-2NEBK3IGDBHIVDC3` (`task/client-non-guard-stops`) — closed, merged `9b9ac6e6`
- `U-KITSXOCYJXDH3JOO` (`task/thrusts-that-fit`) — closed, merged `7285d300`
- `U-AVSPG63QZWPSWJMM` (`task/contact-seen-and-counted`) — active
- `U-MXSDZ3K3MW5UVCQC` (`task/contact-hits-enable-and-trials`) — active

## Verification
- Criterion 1 (D-ENMXGY6ZVKDLQPSP physical contact & D-2YLXXFG42LOA5CWF horse stop): proven by Tasks 3, 4, 5 unit/integration tests and Task 7 `bench:trials`.
- Criterion 2 (cramped vertical choice): proven by Task 2 (`U-YWKMMSPIF7OPNNX2`) unit/sim proofs and `net:hash` neutral parity.
- Criterion 3 (2-DOF bounds, dynamic `max_went_m`, determinism): proven by Tasks 1, 3, 4 brute-force 0-mismatch tests and 1t==4t digest proofs.
- Criterion 4 (player rewind, avatar re-evaluation, Save v30, non-guard client stops, Protocol v26): proven by Tasks 5 & 6 tests and `mise run save:resume`.
- Criterion 5 (`deb19` `<= 8.0 ms` p99, `bench:net <= 3.0 Mbit/s`, `mise run check`, owner approval): proven by Task 7 measurements and owner `dert` sheet sign-off.
