---
created: 2026-12-26
---

# B-UXWYHGG72VPYYI2K A test of the take-over runs close to its time limit

## Why
`test_a_player_who_flies_after_a_fall_takes_a_soldier_only_by_asking` takes 8.6 s on a busy host. The limit was 10 s when this was seen, and is still on GitHub.

## Done-when
- On a host at a load of 90 the test takes less than 5 s, and still fails when a soldier is taken without asking

## Notes
Seen at loads of 45 to 90 on gpc21 (2026-12-26). L-B63T7K7IOOB47TIX: a battle made shorter loses what it proved by accident, so look at what it holds before cutting it.
- It is not the only one. On 2026-12-30, at loads of 105 to 125 on gpc21, two runs of the whole check failed because tests passed their limit of 30 s, other tests each time: test_a_leg_ends_where_the_ground_or_the_nearest_place_changes, test_synthetic_mounted_leans_client_forms_rearing_death_rest_and_reach, test_e2e_player_thrust_horse_stop_latency_bounds_across_rtts_and_phases, test_a_weapon_held_against_a_slash_is_drawn_meeting_it_and_goes_back, test_a_blow_touches_what_the_drawn_weapon_touches. Alone, minutes later, they took 3 to 16 s. The limit counts time on the clock, so it measures the host as much as the test.
- On branch campaign-skills a local check ends a test only after 3 minutes since 2026-12-30, and the learning of that day on the share a check gets says why (mise-tasks/check/tests); main has 60 s until that branch comes in, which was too short here on that day.
- 2026-12-30, a second such test: `test_shipped_banners_fly_over_every_battle` (client/banners_test.pmr) went over its 30 s limit in a full `mise run check` at a load of some 100, and failed it, though its file takes 7 to 11 s alone. It loads the whole battle content again for each of the 28 scenarios, so it grows with each new one. It is also the only test that loads every shipped battle in full, so reading only the names of the formations would be quicker and lose that. A cure has to read the shared tables once and each scenario against them, which `Content.load` in core/battle/content.pmr does not offer yet.
- 2026-12-31, two more, on branch campaign-spike with main as of 2026-12-30 merged in: `test_bodies_sides_and_scenarios_load` (client/scenario_test.pmr) and `test_e2e_player_thrust_horse_stop_latency_bounds_across_rtts_and_phases` (client/served_test.pmr) went over their 30 s in a full `mise run check` at a load of some 80, and pass alone at that load in 5.5 s and 6.1 s, build included.
- 2026-12-31, not a pomar test but the same cause: `test_timeout_maps_to_124_for_command_and_xvfb_startup` (dev/smoke_xvfb_test.py) failed in three full runs of `mise run check` on the busy gpc21, on two branches that do not touch it: it gives its command 1.2 s, and the files the command writes at its start were not there yet when that ended. Alone it passes at a load of 60. The banner test failed in the same run on mounted-bearer-sword, and takes 5.3 s of processor time there against 5.1 s on main.
- 2026-12-31, where that time goes, profiled on deb19 (debug build, 4.8 s): 98 % is `Content.load`, and 88 % of it `Forms.load` in core/battle/forms.pmr, which works out the pose of a rig some 29,000 times a load though only about 12,000 are different, since forms with the same rig and the pieces of one weapon each do it anew. Nothing in it depends on the scenario. Branch campaign-spike splits the shared tables from the scenario (`BaseContent`), but not yet the forms: once that is on main, put the forms into it and let the banner test load it once. Answering a sine of 0 without the sums gives only 4 %. Until then the limit per test is 60 s on a host of ours (mise-tasks/check/tests, with U-6IGK7TKXZMWI73SH).
