---
created: 2026-12-22
---

# B-OSF2PETXS4WPSOJW Keep blood on the ground when the relief is on

## Why
Blood lies 8 mm (`ground.lift_m`, content/render/blood.json) above the exact height formula, but the drawn ground is a coarser mesh. The slice's review compared the two within 100 m of the centre: the mesh is more than 8 mm above the formula over 5 to 22% of the ground and 40 to 50% of the road, 6 cm at worst, so blood sinks into it. render.json ships `relief_scale` 0.0, so it shows only with `--relief-scale`.

## Done-when
- pools and splats stay visible on slopes and the road with the relief on, or the relief is dropped

## Notes
TODO
