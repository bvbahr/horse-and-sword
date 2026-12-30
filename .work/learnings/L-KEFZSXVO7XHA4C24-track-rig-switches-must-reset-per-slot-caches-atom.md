---
date: 2026-12-30
read_if:
  - you edit pose::Track, stand_again, stop_blows, pose_standing, or handle rig switches and corpse transitions
refs:
  - client/pose.pmr#Track
  - client/pose.pmr#reset_track_rig
  - client/pose.pmr#stand_again
  - client/pose.pmr#stop_blows
  - client/pose.pmr#pose_standing
---

# L-KEFZSXVO7XHA4C24 Track rig switches must reset per-slot caches atomically and preserve fallen trunk_yaw

## Observation
Per-slot `Track` caches (`glide`, `posed_mps`, `stopped`) outlive a single body rig across weapon swaps, takeovers, and standing-to-fallen transitions. When a slot switches rigs without resetting its cache, stale limb glide offsets leak across rig bounds or pop corpses, and when an agent falls, `served.pmr` and `observer.pmr` emit `0.0` for dead `trunk_yaw` so `stand_again` pops mid-lean corpses upright unless it restores the last live `glide.trunk_yaw`.

## Why it matters
Recording the active rig on `Track`, resetting caches atomically across `stop_blows`, `pose_standing`, and `stand_again`, and preserving the last live `trunk_yaw` into `stand_again` keep culling bounds sound and live-to-corpse transitions sub-millimetre continuous. This stops applying only if per-agent pose caches are keyed by rig identity or dead views preserve final live `trunk_yaw`.
