---
created: 2026-12-20
---

# B-WRUSU676HYHLY2ON Expand face atlas capacity past 256 tiles if the face roster nears ~200+ tiles

## Why
The 2D GL_R8UI face atlas packs tile index 0..255 into bits 16..23 of pose::Instance.meta (zero instance size growth), leaving 186 of 256 slots free after task/face-variety (70 tiles total). The owner asked whether we might need more than 256 tiles later and agreed to defer expansion until we actually need it.

## Done-when
- Tile indexing supports more than 256 face tiles without growing pose::Instance past its 64 bytes or regressing 5k GPU frame time
- Existing content/render/faces.json tiles and face_groups load unchanged with passing unit tests and renders

## Notes
Deferred from task/face-variety (U-HMSZFNMGHOPEZWRK) at 70 / 256 tiles used (27% capacity).
Since 6f6e6247 a pose::Instance has an unused word, `spare`, which could hold a wider tile index.
