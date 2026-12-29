---
status: accepted
date: 2026-12-29
read_if:
  - you change foot speeds, formation halt ease, or snapshot position precision and far_every cadence
refs:
  - content/battle/units.json
  - content/battle/tuning.json
  - content/net/net.json
  - core/battle/drill.pmr#step_formation
---

# D-4NRJTNTSJJHCS3AD Halve foot speeds, ease halts over 0.5 m, and quantize wire positions at 1/128 m with far_every = 2

## Context
On drive-calls/2026-12-26e-steps-back the owner flagged unnatural reverse sliding after formation halts and asked to halve foot speeds and ease into halts. On drive-calls/2026-12-28-foot-speed-and-halt-ease the owner confirmed ~50% foot speeds (keep-50) and asked for a shorter 0.5 m ease. Forensic diagnosis of ease-window stutter then traced residual 3-frame lurches to 1/32 m wire quantization and 5 Hz far-tier cadence. On drive-calls/2026-12-29-foot-speed-net-ease the owner approved approve-05m and p128.

## Decision
Foot max speeds stay halved in content/battle/units.json while mounted speeds stay unchanged, formations ease both linear and angular speed over arrival_ease_m = 0.5 m with C0 wheel-deadzone ramping, and content/net/net.json uses position_steps_per_m = 128 with far_every = 2 while preserving 20 Hz snapshots and 66 ms interpolation (D-HIF5COZLUTITDA4D).

## Why
- Halving foot speeds and easing over 0.5 m stops formations in 0.63-0.80 s with at most 0.016 m overshoot and no foot velocity reversals.
- Quantizing wire positions at 1/128 m (7.8 mm) and updating far tiers at 10 Hz (far_every = 2) removes sub-1 m/s quantization freezes and far-block extrapolation snaps while staying well inside the 3 Mbit/s upload budget (0.719 Mbit/s worst 1s on eight) and 250 ms order budget (p99 238 ms, 0 late).
- The 1/64 m alternative traded wider field range (1023 m) for coarser steps and 1 late order on eight, and the owner chose p128.

## Consequences
- Signed 16-bit order coordinates at 1/128 m cap addressable battlefields at 511 m across; larger battlefields will need either wider order coordinates or coarser quantization.
- Save version advances to v28 to persist direction-specific sub-ULP formation residuals.
- Cavalry speed tuning and quick march remain deferred until fatigue lands.
