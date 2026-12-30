---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/glide.pmr smooths discrete rest-state trunk_yaw jumps (+45->-45, shortest-arc wrap +170->-170 including under an 80 ms frame hitch from rest or immediately following a 180 deg/s turn in either direction, +45->0, 0->+45) without snap, while keeping continuous 180 deg/s turning lag-free across 20/30/60 FPS (including during an 80 ms hitch and a +180->-180 deg/s turn reversal on the hitch frame itself) via bounded-speed jump detection |wrap(safe-was)| > clamp(3.5 * max(dt_s, 0.0), 0.18, 0.30)
  - Combat landing pose exactness (wound == 1.0, first-observed landings, Stop(at=1.0), early-stopped sync) and bounded glide shift culling soundness (<= 2*pose_shift_most, <= kind_reach) hold with 0 regressions across all lean & non-lean rigs
  - Unit and integration regressions in client/glide_test.pmr and client/pose_test.pmr explicitly cover the 80 ms +170->-170 wrap hitch (from rest and after +180/-180 deg/s moving samples), +45->-45/0/+45 rest jumps, 20/30/60 FPS continuous 180 deg/s turning (steady, 80 ms hitch, and reversal on the hitch frame itself), and combat-landing yaw jumps
  - Zero content/ or core/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-rest-yaw-glide

## Purpose
Smooth discrete rest-state `trunk_yaw` jumps (including shortest-arc `+170° -> -170°` under an 80 ms frame hitch) in `client/glide.pmr` without lagging continuous `180 deg/s` rider torso turning across 20/30/60 FPS, using a bounded-speed jump threshold rather than an uncapped `dt_s` cap or fragile velocity prediction.

## Scope
In: `client/glide.pmr`, `client/glide_test.pmr`, and rest-yaw integration checks in `client/pose_test.pmr`.
Out: `trunk_yaw` plumbing, `apply_lean`, `Track.rig` resets, and combat-landing clearance (`U-J7OXDCCCCLESUOEM`, `task/rig-lean-pose-and-wiring`); `content/` or `core/` edits.

## Context & constraints
- Split from `U-J7OXDCCCCLESUOEM` under `Reviews end` after `astra` Verification Pass 1 showed an uncapped `max(0.15, 5.0 * dt_s)` threshold exceeds a 20° (`0.349 rad`) discrete wrap jump on an 80 ms frame hitch (`0.4 rad`).
- Design (reconciled after `astra` Review Pass 1 on `c61e18ae` proved velocity prediction fails both an 80 ms hitch coinciding with a `+180->-180 deg/s` reversal and a moving->discrete `+170->-170 deg` wrap on an 80 ms hitch): keep `Glide` stateless (no `yaw_vel` field) and fire `yaw_jumped` at rest iff `|wrap(safe_yaw - was_yaw)| > clamp(3.5 * max(dt_s, 0.0), 0.18, 0.30)`. At `20/30/60 FPS` (`dt <= 0.05 s`), `limit = 0.18 rad (10.31 deg)` keeps `180 deg/s` (`<= 9.0 deg`) lag-free; on an `80 ms` hitch, `limit = 0.28 rad (16.04 deg)` keeps `180 deg/s` (`14.4 deg`, steady, starting from still, or reversing `+180->-180 deg/s` on the hitch frame) lag-free while gliding `20.0 deg` (`0.349 rad`) wraps whether from rest or after moving in either direction; for any longer hitch `< glide_s`, `limit` caps at `0.30 rad (17.19 deg) < 20.0 deg`.
- Depends on `U-J7OXDCCCCLESUOEM` (`task/rig-lean-pose-and-wiring`) merging to `main` first.


## Next
Closed after landing `51caa07f` on `origin/main`.

## Evidence
- Merged `--no-ff` onto `origin/main` as `51caa07f` (commits `c61e18ae` + Fix Round 1 `d9e10809`; strictly `client/glide.pmr`, `client/glide_test.pmr`, `client/pose_test.pmr`; 0 `content/` or `core/` edits).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) Verification Pass 1 (`horse-and-sword.rig-lean-rest-yaw-glide-review.01MB252K44DDD8SMCW8D34VM95.11.md`): **APPROVE** on `d9e10809` (0 HIGH, 0 MEDIUM, 0 LOW; both Round 1 findings verified resolved).
- Unit proofs (`client/glide_test.pmr` 11/11, `/scratch/agent1/horse-and-sword/scratch/U-QXY6QBTMGTFNAXWR-fix1/proofs.log`): steady 80 ms `±170->∓170` wrap `init=20.000011 deg`, `first=7.999995 deg (< 10)`, `end=0.0 deg`; moving (`±180 deg/s` both dirs) -> 80 ms wrap `first=7.999995 deg (< 10)`, `end=0.0 deg`; 150 ms wrap `first=15.000013 deg (< 16)`, `rem=4.9999986 deg (> 4)`, `end=0.0 deg`; `+45<->-45`/`+45->0`/`0->+45` `first_frac=0.08333324 (< 0.25)`, `end=0.0 deg`; 588 continuous `180 deg/s` frames across 20/30/60 FPS `steady_lag=3.42e-6 deg`, `hitch_lag=0.0 deg`, `rev_on_hitch_lag=0.0 deg`, `reversal_lag=0.0 deg`, `start_hitch_lag=1.71e-6 deg` (all `<= 0.001 deg`); `landing_err=0.0`; shift bounds `rapid_off=0.22 m <= 0.6 m`, `rapid_drawn=0.202 m <= 0.9 m`.
- Integration proofs (`client/pose_test.pmr` 33/33): `80ms_wrap_first=8.000014 deg`, `mov80ms_wrap_first=8.000014 deg`, `150ms_wrap_first=15.000015 deg`, `sweep_lag=0.0 deg`, `rev_on_hitch_lag=0.0 deg`, `start_hitch_lag=0.0 deg`, `land_pos=0.0 m`, `land_rot=0.0 deg`, `worst_extent=4.107 m <= kind_reach 7.695 m`.
- Gates (`/scratch/agent1/horse-and-sword/scratch/U-QXY6QBTMGTFNAXWR-fix1/gates.log`): `check:quick` (fmt, check-line-starts, reuse, shellcheck), `dp check`, cross-OS `pomar check client --os {linux,macos,windows} --deny-warnings`, `mise run check`, `mise run net:hash` (`0x34a5b8fbf1cdd8de` 1t==4t), and `mise run save:resume` (1t & 4t 300/300 ticks + byte-identical saves) all PASS.

## Harvest
- [x] learning: `L-VTZZHMR4JHH2DM6V` bounded-speed rest-yaw jump threshold handles both hitch reversals and moving wraps (`client/glide.pmr#step`)
- [x] learning: `L-F7TD6KI2O33CKIFH` set `turned = fight` on rest `yaw_jumped` so recovered stopped blows never synthesize mid-strike poses (`client/glide.pmr#step`)
- [x] learning: `L-2ZRIAHC32VVH4EXV` close-range `Rig.pose` blends upright `carried` via `glide.idles()` on `0 -> non-zero trunk_yaw` even with `Idle.off` (`client/pose.pmr#pose_standing`)
