---
created: 2026-12-24
---

# B-PNLZ22B6IUFUO5KW The longest save test runs into its time limit on a loaded host and blocks commits

## Why
`test_host_save_restore_flank_legs_seat_handoff_and_digest_completeness` (core/save/host_test.pmr) needs about 9 s of its 10 s limit, so on this loaded host the commit hook refuses commits that have nothing to do with it: many times on 2026-12-24 alone, a few minutes each, for every worker. A hook that often fails for no reason teaches people to skip it.

## Done-when
- The hook's tests pass ten times in a row at a load of 50 on gpc21
- What the test proves is still proven: each leg of the flank, the seat's hand-over and the digest

## Notes
It holds several proofs in one body (2700 ticks of army_asymmetric beside every restored room, then the seat, then the digest): split it by proof, or start the battle nearer the legs.
