---
created: 2026-12-31
---

# B-FUBQH7QL2ALPE5BL check:traps gives a test the time its slow build needs

## Why
`check:traps` gives a test the 10 s that are pomar's default, and `test_tactical_flank_and_coop_1t_4t_save_v20_parity` takes about that long in its slow build, so on a busy host the check fails for no fault of the code. `check:tests` gives 3 minutes on a host of ours.

## Done-when
- A test in `check:traps` has the time that build needs, on a busy host too

## Notes
- Seen on 2026-12-31: 9.8 s and 10.6 s on gpc21. With `--timeout 3m` all 593 tests pass.
