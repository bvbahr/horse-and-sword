---
created: 2026-12-25
---

# B-EUOV2PBIFA2GYKA3 Calibrate opening_variety_margin for adaptive personas via multi-seed 5-plan sweeps

## Why
Per owner decision Q4 during slice/s-army-commander-2, all adaptive personas ship with opening_variety_margin = 0.0 in content/battle/ai.json so 5-plan score scales can be calibrated cleanly before enabling seeded opening variety in live battles.

## Done-when
- Multi-seed sweeps across balanced and asymmetric matchups calibrate per-persona opening_variety_margin values in content/battle/ai.json so adaptive personas show sensible tactical variety without erratic or poor openings
- 1t == 4t net-hash, save-resume, and bench:trials parity remain clean

## Notes
Harvested at finalize of slice/s-army-commander-2 (U-CPX3BKL3L5BOLRQY, PR #13 merged at 776d7d6).
