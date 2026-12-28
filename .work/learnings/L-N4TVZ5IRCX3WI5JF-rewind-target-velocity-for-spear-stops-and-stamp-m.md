---
date: 2026-12-28
read_if:
  - you change player spear-stop judgment, rewind history persistence, or client melee input tick stamping
refs:
  - core/net/rewind.pmr#History
  - core/battle/sim.pmr#check_horse_at
  - client/served.pmr#take
  - client/view_clock.pmr#peek_s
  - core/net/fighter.pmr#stamp_at
---

# L-N4TVZ5IRCX3WI5JF Rewind target velocity for spear-stops and stamp melee releases with the current frame view clock

## Observation
Evaluating player spear-stops against live post-land velocity misses riders who swerved or braked during network RTT, while stamping mid-frame melee releases against the prior frame's view tick (or flushing client commands before advancing the view clock) adds up to a full render frame of avoidable latency; mixing float and integer tick rounding between draw-timeout checks and command stamping also drops releases right at the hold boundary.

## Why it matters
Lag-compensated hit effects that depend on motion direction must rewind velocity alongside position (and bound loaded velocities against overflow on corrupt saves), and mid-frame combat input must stamp against a read-only peek of the current view clock while `Served.take` advances the view clock before transmitting commands. This holds for any lag-compensated client action sensitive to target velocity or frame-boundary latency.
