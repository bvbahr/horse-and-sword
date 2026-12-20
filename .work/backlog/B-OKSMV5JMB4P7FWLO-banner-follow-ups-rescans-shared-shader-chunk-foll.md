---
created: 2026-12-20
---

# B-OKSMV5JMB4P7FWLO Banner follow-ups: rescans, shared shader chunk, follow-camera blocking, untested refusals

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From s-banners-avatars (U-CRQIJIOCENWV4TLN) and its reviews:
- served.pmr's raise_standards scans every formation each frame, the dead and player-held ones too; rescan only when a bearer falls or is taken;
- standard_stir is pasted into both SHADOW_VERT and BLOCK_VERT in client/shaders.pmr; one shared GLSL chunk would keep shadow and cloth moving alike;
- a standard right in front of the follow camera can hide the view (at a battle's start the avatar stands near its bearer);
- units.pmr's Units.load refusals (unknown unit, unit named twice) and avatars.pmr's three refusals have no tests;
- banners::TABLE_TEXELS (5) is not tied to the Texel variants by a test; adding a Texel without raising it writes into the next banner's row.
