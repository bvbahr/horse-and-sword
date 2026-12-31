---
created: 2026-12-31
---

# B-75T62NRNK32AH3JV Small gaps in the tests of what a frame of the campaign draws

## Why
The fresh review of what a frame of the campaign draws (`campaign-spike/reviews/perf-p3-frame-review.md` on the shelf, APPROVE) left these small things:

- No test notices when a block that is out of sight stops casting its shadow into the picture. `cast_shadows` in `campaign_client/block_render.pmr` serves both ways that the smoke run compares, so a break there shows in neither. `world_scene_test` only proves that such blocks are in the list.
- Nothing holds the wind's allowance (`wind_most` in `campaign_client/block_order.pmr`, factors 0.15 and 1.5) to the sums in `WIND` (`client/shaders.pmr`) that it repeats. If the battle's cloth moves further one day, that much of it vanishes at the edge of the campaign's picture. The smoke run compares at one moment of the wind only. `stirred_most` in `client/pose.pmr` holds the same bounds for the battle, more tightly, but is private to it.
- `Stage.load` in `campaign_client/stage.pmr` loads the figures by a copy of `RenderAssets.load` in `campaign_client/world_scene.pmr` that leaves out what the original does to the lamps, so tests that use it have lamps nobody sees. It cannot call the original while that lies in `world_scene`, whose own imports have tests that use the stage: the assets need a module of their own.
- When the frame's target cannot be made after a change of the window's size, nobody is told, and it is tried again in every frame (`ensure_size` in `campaign_client/world_render.pmr`).
- `block_check` prints how many pictures it compared, but demands no least number.

## Done-when
- [ ] Each is mended, or struck out here with a reason

## Notes
- 2026-12-31, more that no test notices: the picture beginning too near the roofs (Planes.of in campaign_client/world_geom.pmr), the ground's shadow sampler without its comparison, a shadow map told as half as wide, two samples of four in the last pass. And the smoke run never flies far enough for a square's slot to be used again.
