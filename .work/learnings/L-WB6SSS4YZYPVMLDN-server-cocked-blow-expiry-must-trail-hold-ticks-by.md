---
date: 2026-12-28
read_if:
  - you change server-side cocked-blow expiry, fight::hear Way/Blow handling, or fight::get save restoration
refs:
  - core/net/fight.pmr#press_admissible
  - core/net/fight.pmr#expire_press
  - core/net/fight.pmr#hear
  - core/net/fight.pmr#judge
  - core/net/fight.pmr#get
---

# L-WB6SSS4YZYPVMLDN Server cocked-blow expiry must trail hold_ticks by judge.rewind while blocking stale Way events

## Observation
Visual cocking (`w.cocked`) expires at `press + hold_ticks`, but an authoritative server press (`at.press`) can still receive a legal delayed `Blow` stamped at the inclusive `press + hold_ticks` boundary up to `judge.rewind` ticks later. During that rewind grace window, stale `Way` events stamped past `press + hold_ticks` would mutate `w.swing` and turn a reading foe unless explicitly bounded, while clearing `at.press` must preserve `drawn_*` foe-read memory so a wary foe stays guarded.

## Why it matters
Server-side cocked-blow auto-expiry must trail `hold_ticks` by `judge.rewind` (or clear earlier once `latest_stamp > press + hold_ticks` or the avatar falls) and share one `press_admissible` predicate across `hear`, `judge`, and `get`, so RTT releases are never dropped while dead holds never linger and `wary` foe reads stay intact. This holds as long as the host rewinds delayed combat releases.
