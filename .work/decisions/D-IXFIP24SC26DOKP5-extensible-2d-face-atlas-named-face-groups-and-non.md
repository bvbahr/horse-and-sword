---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are adding character faces, hairstyles, headwear, or civilian/elder/noble/clergy bodies, or changing the face atlas, face_groups, HairWrap, or Surface.Hair renderer
refs:
  - content/render/faces.json
  - content/render/bodies.json
  - client/faces.pmr
  - client/shaders.pmr
  - client/pose.pmr
---

# D-IXFIP24SC26DOKP5 Extensible 2D face atlas, named face groups, and non-gruff medieval folk families

## Context
Two iterative owner review sheets on branch face-variety (face-variety and face-variety-r2) extended the weathered warrior face system (D-ZH3RZGOSY5JDPI3L) so non-combatants, women, youths, bards, elders, nobles, and clergy read naturally in gritty_lowfi without altering the 18 weathered warrior tiles.

## Decision
Adopt an extensible content-driven 2D GL_R8UI face atlas (up to 256 16x16 tiles packed in 16x17 cells) with named face_groups, per-tile hair_wrap (short, tousled, long, tied, tonsure, bald) and hair_set (adult, youthful, elder), soft contour/lip/blush/iris palette roles, content-driven hair and iris palettes, Surface.Hair matched to per-agent hair colour, and SplitMix64 seed mixing (resolving B-26H5EQYEHPIMCVJP).

Keep female, youth-girl, elder-female, and noble-female tiles free of lower-cheek/jawline hair pixels (rows 7..15) with 3D long side hair tucked behind cheekbones so 3/4 views never read as sideburns or beards, paired with medieval headwear variants (kerchief, wimple, linen veil/circlet, shawl) and 3D monastic tonsure and balding wraps. Bind existing farmer, craftsman, and peddler bodies to mixed gentle_male + warrior pools while keeping beggar, thrall, and soldiers on warrior.

## Why
The owner approved both rounds on dert, confirming the 70-tile roster (18 unchanged warriors plus 52 folk, youth, elder, noble, and clergy tiles) preserves the grounded gritty_lowfi cohesion while packing tile indices into unused meta bits keeps pose::Instance at 60 bytes and 5k RTX 3080 Ti GPU time unchanged (1.99 / 2.83 ms).

## Consequences
Future face additions and mods add tiles, groups, hair sets, and body face_groups bindings purely in content (faces.json and bodies.json) with 186 of 256 atlas slots still free; expanding past 256 tiles is deferred to backlog until the roster approaches ~200+ tiles.
