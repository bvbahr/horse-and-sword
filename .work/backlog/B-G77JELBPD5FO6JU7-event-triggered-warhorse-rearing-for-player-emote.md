---
created: 2026-12-21
---

# B-G77JELBPD5FO6JU7 Event-triggered warhorse rearing for player emote cue and involuntary rear when stopped by braced spears

## Why
Owner feedback on Round 2 idle-motion review (horse-rearing answer on idle-motion-r2/idle-motion-r2.ask.json) disabled passive standing rearing (rear_prob = 0.0) because rearing reads best when event-driven: either triggered deliberately by a mounted player as an emote cue or triggered involuntarily when an advancing horse is halted by braced spears or pikes.

## Done-when
- Mounted player input or battle event state can trigger the existing hind-hoof-anchored rearing kinematics and rider saddle counter-balance in client/idle.pmr and client/pose.pmr deterministically.
- A horse checked by braced spears/pikes during an advance fires an involuntary rear with content-driven duration/pitch parameters in content/render/idle.json and grounded hind hooves.
- Unit tests and a short locked-camera verification clip confirm clean transition from trot/advance into rear and back to standing or fighting without hoof clipping or rider saddle drift.

## Notes
Origin: idle-motion-r2/idle-motion-r2.ask.json (horse-rearing comment, U-XJH3WKHB5TKANVJD). Reuses existing tested rearing kinematics in client/idle.pmr (evaluate_rear, rear_pitch_deg, rear_hind_ratio, rider_counter_pitch).
