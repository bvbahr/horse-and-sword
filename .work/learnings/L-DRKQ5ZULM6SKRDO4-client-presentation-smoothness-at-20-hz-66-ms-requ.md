---
date: 2026-12-29
read_if:
  - you tune snapshot position quantization, far_every cadence, client interpolation, or extrapolation reconciliation under D-HIF5COZLUTITDA4D
refs:
  - client/served.pmr#view_with_prev
  - client/served.pmr#reset_reconcile_history
  - client/observer.pmr
---

# L-DRKQ5ZULM6SKRDO4 Client presentation smoothness at 20 Hz / 66 ms requires Hermite spans, damped reconciliation, and p128 + far_every = 2

## Observation
Under `D-HIF5COZLUTITDA4D` (20 Hz snapshots, 66 ms interpolation delay), client presentation fixes alone eliminate hard FAR backward teleports and NEAR wheel-halt heading whiplash on shipped `p32 + far_every = 4`, but cannot eliminate low-speed quantization freezes or hold ease-window max jerk under 5.0 mm without finer snapshot cadence and quantization. At 66 ms delay, `p128 + far_every = 2` satisfies all loopback and 100 ms LAN ease bounds (max jerk <= 4.36 mm, zero freezes, zero reversals), while `p64 + far_every = 2` exceeds 5.0 mm on near loopback (6.11 mm) in exchange for double the representable field range (1024 m vs 512 m). Reconciling remote extrapolation jumps also requires tracking the predecessor tick used for braking extrapolation and invalidating span/velocity history across ownership handovers, local prediction, death/respawn, and teleports.

## Why it matters
Network smoothness tuning must keep `rate_hz = 20` and `interpolation_ms = 66` to honor `D-HIF5COZLUTITDA4D`'s 250 ms order budget, trading off `position_steps_per_m` (`p128` vs `p64`) against field range while relying on client Hermite spans and damped reconciliation. Any change to remote snapshot history, ownership release without `set_on`, or teleport handling must preserve reconciliation history invalidation and stride suppression.
