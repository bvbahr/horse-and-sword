---
date: 2026-12-21
read_if:
  - adding or reshaping an edged weapon's body, such as an axe
refs:
  - content/render/bodies.json
  - content/render/poses.json
---

# L-ZNA4WP7T4X6G6O3D A blade leads with its edge only when its block's wide side lies in the body's up-forward plane

## Observation
A rig's blows pitch the weapon about the body's sideways axis, so a blade swings in the body's up-forward plane. Blades built wide across the body met the foe with the flat on every chop; turning them was only a swap of two size values, [thin, long, wide].

## Why it matters
Every new edged weapon (the axe melee.json already names) is built that way in bodies.json from the start, or its chop leads with the flat and needs the same fix.
