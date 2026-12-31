---
date: 2026-12-28
read_if:
  - you animate horse rearing or braking, change snapshot stance flags, or index pose tracks across compacted views
refs:
  - core/net/agent_code.pmr#HALTED
  - client/idle.pmr#step_track_horse
  - client/pose.pmr#pose_standing
  - client/served.pmr#view
---

# L-J2D6FDB3DGPGJEQX Drive horse rears from an authoritative halt bit and key pose settle tracks by stable agent id

## Observation
Client-side kinematic deceleration detection missed true horse spear-stops under coarse frame intervals or slow playback, flooded false rears when far-block snapshot extrapolation decayed, and silently transferred rear state between horses when compacted view indices shifted across snapshot updates.

## Why it matters
Horse rearing is a discrete authoritative event, not a kinematic guess. Carrying an authoritative halt stance flag from the simulation, decoupling rear evaluation from kinematic settling weight, and keying frame-to-frame pose settle tracks by stable roster identity (`agent.agent`) prevents both missed rears and false rears across playback speeds, long frames, and partial snapshot updates. This holds as long as clients render partial or compacted agent views from discrete snapshots.
