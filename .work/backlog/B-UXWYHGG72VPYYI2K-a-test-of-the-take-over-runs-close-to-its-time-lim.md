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
