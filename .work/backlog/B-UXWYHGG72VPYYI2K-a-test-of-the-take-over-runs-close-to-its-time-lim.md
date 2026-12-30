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
- It is not the only one. On 2026-12-30, at loads of 105 to 125 on gpc21, two runs of the whole check failed because tests passed their limit of 30 s, other tests each time: test_a_leg_ends_where_the_ground_or_the_nearest_place_changes, test_synthetic_mounted_leans_client_forms_rearing_death_rest_and_reach, test_e2e_player_thrust_horse_stop_latency_bounds_across_rtts_and_phases, test_a_weapon_held_against_a_slash_is_drawn_meeting_it_and_goes_back, test_a_blow_touches_what_the_drawn_weapon_touches. Alone, minutes later, they took 3 to 16 s. The limit counts time on the clock, so it measures the host as much as the test.
- On branch campaign-skills a local check ends a test only after 3 minutes since 2026-12-30, and the learning of that day on the share a check gets says why (mise-tasks/check/tests); main still has 30 s until that branch comes in.
