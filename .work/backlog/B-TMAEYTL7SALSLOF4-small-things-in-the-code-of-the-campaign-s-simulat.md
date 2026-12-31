---
created: 2026-12-31
---

# B-TMAEYTL7SALSLOF4 Small things in the code of the campaign's simulation

## Why
Left by the review of the campaign's simulation (U-KP5QYBLBPWI2HXXB, Stage P1). None is a fault that a player meets.

- `tb_str` may cut a character of several bytes in two.
- Some 15 tests are named after stages (`gate_b4`, `stage6a`, `v3`) and not after what they test.
- Loading a game builds the derived state up to three times.
- `rebuild_holding_caches` repeats the growth that `ensure_lot_hash_capacity` does.
- The kept routes and the landmarks of the roads save about 6 ms of a day of 86 between them, so they may not be worth their code.

## Done-when
- Each is mended, or struck out here with a reason

## Notes
TODO
