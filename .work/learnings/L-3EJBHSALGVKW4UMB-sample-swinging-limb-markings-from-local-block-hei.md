---
date: 2026-12-20
read_if:
  - you are shading socks, boots, greaves, hooves, cuffs, or other height-banded markings on swinging leg or arm blocks in BLOCK_FRAG
refs:
  - client/shaders.pmr
---

# L-3EJBHSALGVKW4UMB Sample swinging limb markings from local block height rather than world height above ground

## Observation
Evaluating height-banded limb markings such as horse socks, stockings, and hooves from world height above ground (world.y - v_ground_y) causes the markings to slide up and down the cannon bone over each gait cycle because a tilted swinging leg raises its lower end in world space at peak stride. Sampling normalized block-local height (local_pos.y + 0.5) locks hooves and sock boundaries rigidly to the swinging block across every gait phase.

## Why it matters
Articulated rigid-block legs and arms swing through large pitch angles during marches and charges, so any anatomical or worn boundary painted in the fragment shader must stay anchored in block-local coordinates rather than world elevation.
