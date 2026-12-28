---
created: 2026-12-28
---

# B-47SXBXL5IVTIL2VF Tighten serve_test loopback NoRoom sensitivity and refusal burst loops

## Why
Two loopback tests in `core/net/serve_test.pmr` have minor `NoRoom` robustness or sensitivity gaps: (1) lines 833–844 gate burst and steady-state assertions on cumulative `report.no_room == 0`, so `NoRoom` occurring exclusively during join or greeting relaxes later burst assertions (`astra` Low finding on `U-BEQ7FPYBCPD7QM6Z`); (2) pre-existing `test_a_turn_refuses_more_than_its_scratch_would_hold_at_once` (lines 315–347) bursts 100 wrong-version replies in one `hear()` call and loops on `caller.refusals < REFUSED`, which could wedge on hosts with very small OS send buffers if a refusal hits `NoRoom`.

## Done-when
- `test_eight_seat_full_battle_burst_converges_fairly_over_loopback` tracks post-greeting `NoRoom` separately from join/greeting `NoRoom` so burst assertions stay strict when only greeting experienced pressure.
- `test_a_turn_refuses_more_than_its_scratch_would_hold_at_once` handles `NoRoom` on refusal replies without wedging on small send buffers.

## Notes
Grouped Low items from `task/eight-seat-snapshot-send-burst` (`U-BEQ7FPYBCPD7QM6Z`, 2026-12-28).
