---
created: 2026-12-30
---

# B-KGGKB46AVNVLKAVB Take up what pomar 0.2.0 offers, or say why not

## Why
pomar 0.2.0 does some things for us that we do ourselves, and code of our own that the compiler or its library covers is code to keep up for nothing. None of it is urgent, so it was left out of the move.

## Done-when
- Each candidate below is taken up, or dropped with its reason

## Notes
- `std/hash::siphash24` for the hand-written one in `core/net/cookie.pmr`.
- SHA-256 from `std/crypto` for the one in `client/ui/font.pmr`.
- `pomar test --failed` and `--slowest` for the check tasks, once s-fast-commits has settled them.
- `std/prop` for the test that feeds random bytes to the wire reader.
- `unchecked()` slices for the hot loops of `core/battle/sim.pmr`: read L-XEHXHN3PGFJNZRYU first, which found little to gain from dropping the checks everywhere.
- `toolchain/check-line-starts.sh`: the compiler now refuses nearly every line it looks for. What still passes is in L-QOMVWHCSGFUU5BKG; weigh that against a check that also refuses good code.
