---
created: 2026-12-23
---

# B-MEKQ62E4D6LOJY55 Polish tactical AI rear-wing screen bypass and doctrine loader checks

## Why
Independent Opus xhigh round-3 verification review of slice/s-tactical-brain (U-EBKB7IFKA4A3N4F7, opus-xhigh-rereview-2.md) approved the merge with one non-blocking Minor and four small Nits that are worth cleaning up before broader mod or campaign-map tuning.

## Done-when
- ScreenFlank adds a mirrored rear bypass leg with an explicit finished-sideways latch when a stationary threat parks behind an open wing, covered by a regression test
- Remaining hardcoded tactical factors (`stall_timeout_ticks / 2` and `2.0 * reinforce_gap_m`) move into `content/battle/ai.json`
- Doctrine loader enforces `flank_plan_slack_m + flank_reval_relax_m >= arrive_tol_m` and a cadence-aware `line_sync_horizon_m` minimum
- Flank stall carry-over restores the progress anchor alongside `stall_ticks`, and the stale `ai_test.pmr` horizon fixture/comment is refreshed

## Notes
From slice/s-tactical-brain (U-EBKB7IFKA4A3N4F7) Opus xhigh round-3 review (`http://10.11.1.21:8766/_/s/kkvrwf2omh`):
- Minor 1 (`core/battle/ai.pmr` `compute_screen_order`): when a screener starts beside or ahead of its wing ally and a stationary threat sits behind that ally on an open map, the forward-only Stage 2 leg has no rear mirror and forgets the sideways leg finished.
- Nits 1, 2, 4, 5: remaining inline ratios (`stall_timeout_ticks / 2`, `2.0 * reinforce_gap_m`), tighter cross-field validation in `core/battle/content.pmr`, restoring progress anchor on flank stall carry-over, and refreshing the old `lead=16 / reissue=8 / horizon=16` test fixture and `arrival_distance` comment in `core/battle/ai_test.pmr`.
