---
date: 2026-12-30
read_if:
  - modifying client/observer.pmr reaction feeds, multi-tick rendered frame stepping, or sample_views latching
refs:
  - client/observer.pmr#begin_frame
  - client/observer.pmr#step_tick
  - client/observer.pmr#sample_views
---

# L-ZDZTMUC6BRM7WLKR Scope observer reaction priority to begin_frame rather than step_tick and latch outranked impacts

## Observation
When multiple simulation ticks execute within one rendered observer frame, resetting reaction precedence per `step_tick` lets a lower-priority tick-N+1 `Checked` or `Blocked` overwrite a tick-N `Hit`, and skipping `last_react` latching on outranked impacts leaks them onto the next quiet frame.

## Why it matters
Resetting per-agent `react_frame_rank` in `begin_frame()` while unconditionally latching `last_react` in `step_tick()` preserves `Hit > Blocked > Checked` across multi-tick frames without re-emitting suppressed impacts later.
