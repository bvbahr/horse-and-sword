---
created: 2026-12-26
---

# B-UXWYHGG72VPYYI2K A test of the take-over runs close to its time limit

## Why
`test_a_player_who_flies_after_a_fall_takes_a_soldier_only_by_asking` takes 8.6 s of its 10 on a busy host, so the commit hook fails on it again and again and is run over, though nothing is wrong.

## Done-when
- On a host at a load of 90 the test takes less than half of its limit, and still fails when a soldier is taken without asking

## Notes
Seen at loads of 45 to 90 on gpc21 (2026-12-26). L-B63T7K7IOOB47TIX: a battle made shorter loses what it proved by accident, so look at what it holds before cutting it.
- 2026-12-30, a second such test: `test_shipped_banners_fly_over_every_battle` (client/banners_test.pmr) went over its 30 s limit in a full `mise run check` at a load of some 100, and failed it, though its file takes 7 to 11 s alone. It loads the whole battle content again for each of the 28 scenarios, so it grows with each new one. It is also the only test that loads every shipped battle in full, so reading only the names of the formations would be quicker and lose that. A cure has to read the shared tables once and each scenario against them, which `Content.load` in core/battle/content.pmr does not offer yet.
- 2026-12-31, two more, on branch campaign-spike with main as of 2026-12-30 merged in: `test_bodies_sides_and_scenarios_load` (client/scenario_test.pmr) and `test_e2e_player_thrust_horse_stop_latency_bounds_across_rtts_and_phases` (client/served_test.pmr) went over their 30 s in a full `mise run check` at a load of some 80, and pass alone at that load in 5.5 s and 6.1 s, build included.
