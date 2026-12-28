---
date: 2026-12-28
read_if:
  - aiming or editing melee strike poses in content/render/poses.json or debugging pose_test let-go jump bounds
refs:
  - content/render/poses.json
  - client/pose_test.pmr#test_no_weapon_jumps_as_a_blow_is_dropped_recovered_or_let_go
---

# L-LKLNRBPZC6UU3OZB Shift wind_up arm yaw with straight-blow strike yaw to preserve let-go jump headroom

## Observation
Aiming a straight melee blow inward by increasing only its `strike` arm `yaw_deg` in `content/render/poses.json` enlarges the wind-up-to-strike sweep and can trip the per-tick let-go discontinuity bound in `client/pose_test.pmr#test_no_weapon_jumps_as_a_blow_is_dropped_recovered_or_let_go` (for `spear overarm`, shifting `strike` alone exceeded the 0.0645 m bound at 0.0646 m). Shifting the matching `wind_up` arm `yaw_deg` by the same inward delta preserves the original 3.1 degree sweep and keeps roughly 12 percent headroom below the jump limit while still landing on the centerline.

## Why it matters
When adjusting straight melee strike aims in `content/render/poses.json`, check whether `wind_up` should track the inward `yaw_deg` change rather than backing off the strike aim toward the right. This stops applying if the pose continuity bound or blow wind-up transitions change materially.
