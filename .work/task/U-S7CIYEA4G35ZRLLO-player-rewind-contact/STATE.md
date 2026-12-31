---
phase: finalize
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - 'With contact_hits on, a player''s blow lands on the first thing the drawn weapon touches, judged tick by tick against where everybody stood on that player''s screen: the verdict names who was touched, a comrade or a start inside anybody blocks it without harm, and a hit on the first tick of the strike is told on that tick'
  - A blow judged late (high delay) gives the same verdict as the same blow judged tick by tick
  - 'A soldier''s blow that touches a player''s avatar is judged anew by touch against the guard, facing and place that player had on their own screen: a guard raised blocks it, a guard dropped lets it hit, a step out of reach makes it miss'
  - A comrade's blow that is stopped on an avatar never tells that player that they are struck, and a blow left to the host still marks its striker as stopped
  - A striker whose drawn weapon is not in the first slot deals and tells of the right weapon
  - The host's save carries what this adds, through a resume in the middle of a strike and through edited content; the wire format does not change; with contact_hits off nothing changes (net:hash); the host's tick stays in its budget with the players of battle-coop-paced-1t
---

# task/player-rewind-contact

## Purpose
Blows struck by players, and blows struck at them, are decided by what the drawn weapon touches (D-ENMXGY6ZVKDLQPSP), as soldiers' blows already are behind `contact_hits`, and still by what the player saw on their own screen.

## Scope
In: `core/net/{rewind,fight,snapshot,room}.pmr` and their tests, `world::Blow` and what fills it in `core/battle/sim.pmr`, the host's part of the save
Out: how a stop without a guard is drawn (Task 6 of the slice), switching `contact_hits` on (Task 7), aiming a blow up and down (`B-3KDWCCLV7T4LXUMF`)

## Context & constraints
- Step 5 of the slice's PLAN; the design is section 3.3 of the shelf's `m2-drive-handoff/s-contact-hits-plan-REPORT.md`, whose version numbers are old.
- Soldiers' blows land by touch since `59ba55fa` (`core/battle/strikes.pmr`, `sim::land_touch`); players must be judged by the same rules, a start inside a comrade included (the owner, 2026-12-30).
- `contact_hits` stays off on main.


## Next
Landed as `f428c486`, with `contact_hits` off.

## Evidence
- `ba4bf81b` (2026-12-30, the coder's figures, under review; logs in `gpc21:/scratch/agent2/horse-and-sword/U-S7CIYEA4G35ZRLLO-coder1/`): criteria 1 to 5 each held by tests in `core/net/contact_blows_test.pmr`, first touch also by brute force in the crush fuzz of `core/net/fight_test.pmr`, and a soak of 60 seeds of 1,500 ticks broke no rule. Some 60 breakages tried; the one real fault they showed (a player who leaves a body and comes back still landed its blow) is mended.
- The host's tick on deb38, 5,040 men and 8 players, median p50 / p99 in ms, switch on: 2.69 / 3.34 before, 2.56 / 3.13 after; switch off 2.52 / 3.15 and 2.49 / 3.15. The paced run was over its 8 ms there before the change as well, so the budget is not proven until `bench:gate` runs on its own host.
- Gates on `ba4bf81b`: all pass but two. `mise run check` failed three times on tests out of time at 30 s on the loaded host: once a save test in `core`, else tests of the untouched `client` and one of `dev/smoke_xvfb_test.py`; `core` passed whole twice. The smoke passed with one job at a time only.
- Independent review of `ccb2deb7..ba4bf81b` (2026-12-31; its tests in `gpc21:/scratch/agent2/horse-and-sword/U-S7CIYEA4G35ZRLLO-review1/`): changes needed. A striking player's own pose is not corrected for the way their blow took to the host, so at 5 to 6 ticks 13 of 185 told blows of soldiers go against the player's screen, about half of them as lost health. The rest is low: six rules that no test holds. Soldiers and players strike by the same rules in 600 scenes each; with the switch off the hashes are the base's; `judge` alone costs 0.46 / 0.64 ms with 8 players striking and 1.02 to 1.06 / 1.46 to 1.54 with all 500 ms late, against 0.36 and 0.48 at p50 before (deb38).
- The fix round, and its verification by the same reviewer at `e40e995b` (2026-12-31): the player's own pose is now mended for the way their blow took. In a crush of 4 striking players, 6 seeds of 1,500 ticks, no told blow goes against the player's screen: 0 of 102, 104, 104 and 83 at 1, 3, 5 and 6 ticks. In the staged grid 11 of 5,184 differ at 100 ms and 100 at 200 ms, none to the player's harm. Kept poses compared over 36,000 ticks, saving and resuming between the hearing and the ruling over 47 blows, and 27 breakages: nothing that needs mending.
- Its cost on deb38, old and new at the same time on a core each, 8 players striking, p50 / p99 in ms: `judge` in time 0.49 / 0.65 and 0.48 / 0.66, all 500 ms late 1.15 / 1.71 and 1.12 / 1.68; `hear` of all eight late 0.220 / 0.269 and 0.232 / 0.294. With the switch off the hashes at 900, 1,800 and 3,600 ticks are the same.
- Landed (2026-12-31): on `378dac95` `mise run check` "passed, and may go to main", and pomar check for linux, macos and windows, fmt, line starts, reuse, dp check, `net:hash`, `save:resume` and the smoke on deb19 all exit 0. `bench:gate -- sim` on its own host is within in all six, p50 / p99 in ms: battle-coop-paced-1t 2.36 / 3.98 of 8, battle-crush-1t 3.97 / 5.13 (its third run; the first was noisy, the second found no quiet host), battle-crush-4t 1.43 / 2.23.

## Harvest
- [x] decision: amend D-LNJPTNUS33QTGKEP: a player's avatar carries `spent` too when a host judges
- [x] learning: on foot the trust in a player's stated place counts per tick, so at a high delay the first ticks of a strike may use the host's place
- [x] backlog: `w.react` is not in the save, so the numbers of reactions start anew after a resume (true before this task)
- [x] backlog: dropped: three client tests write to fixed paths under `/tmp` only when run without the environment of `mise`
- [x] owner, with Task 7: within about 1.6 m every thrust starts inside the foe and is blocked at once; and a player hears nothing of a soldier's blow that starts inside them
- [x] note for Task 6: a player's quick blow is judged by the facing at its release (D-2TVDGNTQUKDEOZSP) while the client's blade follows the camera; draw the blow at the facing of its release
- [x] note for Task 7: blades that pass through the player on their screen with nothing told, since the battle never had them touch: 9 for 44 told at 100 ms, 24 for 38 at 200 ms, all in the player's favour
- [x] note for Task 7: a player who lies about their place within the allowed 1 m hurts with 26 of 76 staged sword blows against 10 honest ones; main has the same limits
- [x] backlog: a horse stop is measured at the tick's start for a soldier and at its end for a player, 5 of 43 staged cases differ
- [x] note for Task 7: a blow the player parried on their own screen can go on in the battle to somebody behind, since their weapon was not up there yet: at most 0, 1, 5 and 1 blows at 1, 3, 5 and 6 ticks, beside 83 to 104 told
- [x] test, with Task 6: `test_what_a_player_does_is_kept…` misses a mend that starts one tick off, since its reference is mended by the same code; `test_review_recorded` in the reviewer's `fix_invariants_fight_test.pmr` takes it before `hear`
