---
created: 2026-12-22
---

# B-NUBMPFSQ6WYGNGH4 Marks on the round shields, by player or by faction

## Why
The owner chose plain shields "for now. But maybe we'd add so that it is customizable and/or that some factions use specific marks" (drive-calls/2026-12-22h-period-kit, 2026-12-22).

## Done-when
- Content says which mark a faction's shields carry, and a player can choose their own

## Notes
- Five marks were drawn (band, diamond, chevron, rings, whirl), with their shader code, at f2a1510. The whirl can look like a hooked cross from afar.
- The middle tier's mark must stand 3 cm off the plate, not 3 mm, or it flickers beyond 75 m.
- A mark painted by the shader should take its colours from banner_trim in sides.json; f2a1510 has them in the shader. The shield is boards turned by 45 degrees, so the shader paints only what repeats by 45 degrees.
