---
created: 2026-12-20
---

# B-BSRBWJG3QEZKZD6I Banners with effects in the battle: cohesion, morale and manoeuvre

## Why
TODO: the need or problem, and who has it.

## Done-when
- A formation's standard bearer is sim state, chosen by content rules, saved and in the hash
- The banner's effect on cohesion, morale and manoeuvre is content, as the owner sets it

## Notes
The owner (2026-12-20): banners should have effects in the game: a formation's cohesion, its morale, and its ability to manoeuvre as a body on the field (strategic manoeuvre).

Today a banner is render-only (s-banners-avatars, U-CRQIJIOCENWV4TLN): which banner a formation flies is render content, and each client picks the bearer from the soldiers it receives, so nothing about it is in the sim, the hash or the save. Once a banner affects play, the bearer becomes sim state: chosen by the host's rules, saved, hashed, sent; the banner's look stays render content.

Open design calls for the owner: what the standard does for cohesion and morale (radius, rally, losing it), whether it can be captured, what "able to manoeuvre" means (orders a formation without its standard cannot take, slower or looser drill), and how players read it.
