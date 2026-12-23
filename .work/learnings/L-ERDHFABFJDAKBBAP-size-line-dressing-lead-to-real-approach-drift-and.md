---
date: 2026-12-23
read_if:
  - you tune line dressing, synchronization, or march waypoints in ai.json or core/battle/ai.pmr
refs:
  - core/battle/ai.pmr#decide_side
  - content/battle/ai.json
---

# L-ERDHFABFJDAKBBAP Size line-dressing lead to real approach drift and give advancing blocks a lookahead horizon

## Observation
A `line_sync_lead_m` of 16 m never triggered on `coop` because faster swordsmen only outran spearmen by about 11 m before contact, leaving the advancing line staggered. Tightening `line_sync_lead_m` to 6 m dressed the line to roughly 2.2 m, but issuing waypoints only 6 m ahead caused formations to enter Layer 2 arrival braking between 1 s decisions. Giving advancing blocks a separate `line_sync_horizon_m` ahead of `line_sync_lead_m + waypoint_reissue_m` kept full march speed while preserving the 6 m dressing cap.

## Why it matters
Dressing thresholds must be checked against actual inter-unit speed drift over a battle's approach distance, not chosen in the abstract, and the lookahead distance for march waypoints must stay strictly above Layer 2 arrival deceleration plus decision cadence so synchronized lines do not stutter.
