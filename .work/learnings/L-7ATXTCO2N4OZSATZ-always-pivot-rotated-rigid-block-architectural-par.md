---
date: 2026-12-20
read_if:
  - you are adding tilt_deg or roll_deg blocks to buildings, tents, props, or bodies.json generators
refs:
  - client/pose.pmr
  - content/render/bodies.json
---

# L-7ATXTCO2N4OZSATZ Always pivot rotated rigid-block architectural parts around their own centre or an explicit hinge

## Observation
The pose transform applies tilt_deg and roll_deg around the block's pivot before adding the rotated centre offset. Leaving pivot at the body origin while placing a rotated brace, corbel, stone, or hanging cloth at a large centre offset orbits the block far away from its intended wall or roof position. Setting pivot to the part's world position with centre at zero rotates the block strictly in place, reserving origin pivots solely for ground-hinged stakes or poles.

## Why it matters
Preventing silent orbit offsets avoids floating props and crooked braces when authoring or generating complex multi-block structures, and makes procedural body generators safe to assert at build time.
