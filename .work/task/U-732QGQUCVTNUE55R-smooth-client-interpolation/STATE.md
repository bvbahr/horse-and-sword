---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - client/served.pmr uses cubic Hermite position/velocity span interpolation (with safe teleport/respawn linear fallback), exponentially damped error reconciliation (tau ~ 90 ms) across extrapolation/loss transitions, monotonic forward travelled_m accumulation, and interval-clamped velocity heading eliminating wheeling-halt whiplash
  - client/observer.pmr renders unmounted AI heading from authoritative prev/curr face_x/face_y without velocity-override whiplash, and client/idle.pmr filters deceleration in step_track_with so quantized speed steps or single-frame cliffs do not chatter halt_at_s
  - Automated headless 60 fps ease-window smoothness regressions in client/served_test.pmr and client/idle_test.pmr pass all pre-declared disproving bounds across near wheeling halts and far straight halts on both loopback and LAN (100 ms RTT / 20 ms jitter / 1% loss), including 66 ms interpolation_ms with p128 + far_every=2 (0 freezes, 0 backward teleports >= -0.5 mm, RMS jerk <= 2.0/3.0 mm and max <= 5.0/8.0 mm, heading <= 8.0 deg, <= 1 settle arm) and suppressed snaps on shipped p32 + far_every=4
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, dp check, mise run check, check:traps, net:hash (1t==4t), save:resume, and smoke all pass with zero changes to content/net/net.json or sim determinism
---

# task/smooth-client-interpolation

## Purpose
Eliminate client-side presentation stuttering during formation halts and wheeling eases across `client/served.pmr`, `client/observer.pmr`, and `client/idle.pmr` without changing wire formats, `content/net/net.json`, or `D-HIF5COZLUTITDA4D`'s 20 Hz / 66 ms budget.

## Scope
In:
- `client/served.pmr`: cubic Hermite span interpolation using existing `(x, y, vel_x, vel_y)` endpoints (with teleport/respawn/invalid-span linear fallback), exponentially damped error reconciliation (`tau ~ 90 ms`) across extrapolation/packet-loss transitions, monotonic forward `travelled_m` stride accumulation, and interval-clamped velocity heading (`within +/- half_bucket` of authoritative `state.face` with smooth speed blend).
- `client/observer.pmr`: authoritative `prev/curr` `face_x/face_y` heading for unmounted AI (removing wheeling-halt velocity-override whiplash).
- `client/idle.pmr`: filtered deceleration in `step_track_with` so quantized speed steps and single-frame cliffs do not chatter `halt_at_s`.
- Automated headless 60 fps ease-window smoothness regressions in `client/served_test.pmr` and `client/idle_test.pmr` covering both loopback and LAN (`100 ms RTT / 20 ms jitter / 1% loss`), near wheeling halts and far straight halts, plus side-by-side probe numbers for `p64` vs `p128` with `far_every = 2` at `interpolation_ms = 66 ms`.
Out:
- Changing `content/net/net.json`, wire protocols (`core/net/`), `core/battle/` simulation physics, or reopening `D-HIF5COZLUTITDA4D` (`rate_hz = 20`, `interpolation_ms = 66`). Content tuning (`far_every`, `position_steps_per_m`) is evaluated separately with owner sign-off under `U-F6JCLFMVXRIZWWKT`.

## Context & constraints
- Driven by forensic root-cause investigation of owner's ease-stutter defect (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-F6JCLFMVXRIZWWKT-diag/report.md`), which proved Layer 1 sim (`drill.pmr`/`sim.pmr`) and Layer 4 filming (`slow.so`) are smooth (`max_pixel_diff = 0`) and isolated all 5 root causes to snapshot quantization/cadence + client interpolation/reconciliation/heading/stride/settle.
- Structural constraint `D-HIF5COZLUTITDA4D`: keep `rate_hz = 20` and `interpolation_ms = 66` so the 250 ms order budget holds; client smoothness mechanisms must work cleanly at `interpolation_ms = 66`.
- Unblocks clean re-filming and owner review of `U-F6JCLFMVXRIZWWKT` (`task/foot-speed-and-halt-ease`).


## Next
Finalized and closing after `astra` Verification Pass 1 APPROVE (`0H/0M/0L`) and green post-merge gates on `main` (`f7593169`).

## Evidence
- Implementation commits `c9fbb074` + Fix Round 1 `e8cbf444` merged `--no-ff` onto `main` (`f7593169`), touching only 6 client files (`client/{served,served_test,observer,observer_test,idle,idle_test}.pmr`; `content/`, `core/`, `.work/` completely untouched, preserving `D-HIF5COZLUTITDA4D`).
- Independent `astra` Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.smooth-client-interpolation-review.01MB1JV5M8WZE02WQMXRKXCQR4.10.md`): **APPROVE** (`0H/0M/0L`, all 4 Round 1 findings resolved: reordered extrapolation predecessor tracking `prev_prev_tick`, ownership/handover reconciliation history invalidation `reset_reconcile_history`, teleport `travelled_m` suppression at `frame_s > 0` and `frame_s == 0`, negative stride check & shipped-`p32` frame counts).
- Raw before/after 60 fps ease-window metrics (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-732QGQUCVTNUE55R-smooth-client/baseline.log` vs `after-fix1.log`):
  - Shipped `p32 + far_every = 4 + 66 ms`: FAR reversals `3 (-30.58 mm) -> 0 (-0.49 mm)`, FAR RMS jerk `10.53 -> 1.32 mm` (`8.0x`), NEAR wheel-halt heading err `36.56 deg (28.99 deg rev) -> 5.65 deg (0.00 deg rev)`, stride violations `6 -> 0`, settle arms `3 -> 1`.
  - `p128 + far_every = 2 + 66 ms`: passes all 6 pre-declared bounds across NEAR/FAR × loopback/LAN (`0` freezes, `0` reversals, `max_j <= 4.36 mm`, `tr_v = 0`, `hdg_rev = 0.00 deg`, `settle = 1`).
  - `p64 + far_every = 2 + 66 ms`: passes 23/24 cells (NEAR loop `max_j = 6.11 mm > 5.0 mm`), recorded as range trade-off (`1024 m` vs `512 m`) for `U-F6JCLFMVXRIZWWKT`.
- Full post-merge gates on `main` (`f7593169`, `gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/post-merge-smooth-client.log`): cross-OS `pomar check . --os linux|macos|windows --deny-warnings`, `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint`, `dp check`, `mise run check`, `mise run net:hash` (1t == 4t == `0x96d4ee2f53ebfc43`, bit-identical to pre-merge `main`), `mise run save:resume` (4/4 byte-identical), and `mise run smoke` (`smoke-resume` PASS) all passed.

## Harvest
- [x] learning: Filter deceleration and evaluate settle before re-latching `halt_at_s` in `client/idle.pmr` -> `L-ZDXLXDZEGZEJLJNQ`
- [x] learning: Client presentation smoothness at 20 Hz / 66 ms requires Hermite spans, damped reconciliation, and `p128 + far_every = 2` -> `L-DRKQ5ZULM6SKRDO4`
