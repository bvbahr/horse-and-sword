---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are integrating art-style-sketches into main, changing gritty_lowfi materials, faces, cloth, LOD tiers, terrain, or landscape props
refs:
  - content/render/styles/gritty_lowfi.json
  - content/render/render.json
  - content/render/faces.json
  - content/render/bodies.json
  - client/terrain.pmr
---

# D-ZH3RZGOSY5JDPI3L gritty_lowfi is the chosen battle art direction for post-M0 rendering

## Context
Seven iterative owner review sheets on branch art-style-sketches (art-styles, gritty-materials, weathered-faces, cloth-and-folk, turd1-validation, haze-ab, terrain-and-foliage) narrowed five candidate styles down to gritty_lowfi and refined every surface layer against real gpc21 and turd1 hardware budgets.

## Decision
Adopt gritty_lowfi as the target visual style for post-M0 battle rendering, with all locked visual pillars:
- Forged GGX PBR materials with procedural sky/horizon/ground IBL, 4-in-1 riveted chainmail (Surface.Mail), burnished steel helms and honed blades, scarred shields, wool twill, linen, burlap, straw, and shared skin tones.
- Eighteen baked 16x16 weathered warrior face masks (D-C56RD5VX7RJ525IP) uploaded as one 16x288 GL_R8UI atlas on front faces with row_offset = 0 and raised cavalry helm/nasal clearance.
- Layered cloth, stitched appliqué heraldry, 3-lappet gonfalons, tapered cavalry lance pennons, seam-continuous wind displacement, and five common-folk civilian archetypes (beggar, thrall, farmer, craftsman, peddler).
- Adopted +25% default LOD reach (75 m full, 200 m mid, plus +25% fragment shader detail distances) after confirming >=60 fps on turd1.
- Rolling northern-European analytical valley terrain (valley_radius_m 95 m, hill_height_m 36 m, undulation_m 2.1 m), S-curving rutted cart road, slope-driven grey-slate scree, and eight medieval landscape prop kinds (pine_tree, oak_tree, birch_tree, bush, stump_log, boulder, stone_wall, wood_fence) with 3-block far LOD canopies while baseline remains flat on y = 0.

## Why
The owner selected gritty_lowfi for its grounded, realistic medieval feel on blocky rigid-part characters and verified through matched shots and hardware benchmarks that this full stack preserves tactical readability across eye-level and commander views within the gpc21 and turd1 frame budgets.

## Consequences
Post-M0 graphics integration and future polish (soldier variety ladder, item/inventory models) build on the gritty_lowfi renderer and content pipeline preserved on branch art-style-sketches (worktree gpc21:/scratch/agent2/horse-and-sword/art-styles).
