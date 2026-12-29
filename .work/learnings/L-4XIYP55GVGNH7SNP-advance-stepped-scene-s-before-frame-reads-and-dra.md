---
date: 2026-12-28
read_if:
  - you change stepped_run, Mode.Shots, Mode.Bench, scene_s, or BattleLoop shutdown in client/main.pmr or client/stepped.pmr
refs:
  - client/play_battle.pmr#BattleLoop
  - client/main.pmr#paces_host
  - client/stepped.pmr#finish
---

# L-4XIYP55GVGNH7SNP Advance stepped scene_s before frame reads and drain final ticks before closing host

## Observation
On hosted stepped runs, advancing `client.scene_s` at the end of the frame callback left `melee`, `stands`, `stance`, `avatar.steer`, and `spectate_gate` reading a 1-frame stale clock, and tearing down the host without draining the final frame's allowed ticks caused fast and slow runs to diverge on even frame counts.

## Why it matters
Setting `client.scene_s` at the top of the frame callback and draining the last frame's stepped budget via `stepped::finish` before closing the served client ensures hosted `--bench` and `--shots` runs execute the exact same ticks and end with identical alive counts across fast, 15 fps, and PNG-stalled frame rates.
