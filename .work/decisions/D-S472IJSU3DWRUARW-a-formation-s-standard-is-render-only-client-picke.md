---
status: accepted
date: 2026-12-20
read_if:
  - you change banners, standard bearers, or make banners affect the battle
refs:
  - content/render/banners.json
  - client/served.pmr#raise_standards
  - client/banners.pmr
---

# D-S472IJSU3DWRUARW A formation's standard is render-only: client-picked bearer, crossbar cloth facing the formation's way

## Context
s-banners-avatars gives each formation a standard so players tell formations apart by look. The first cut put the banner's name in battle content; review found that ties a look to the content digest, so a re-coloured banner would break joins and saves.

## Decision
Which banner a formation of two or more flies is render content, mapped by battle and formation in banners.json. Each client picks the bearer: the standing member no player holds, nearest the formation's middle, kept until he falls or is taken. The cloth hangs from a crossbar facing the formation's way, so the cameras behind a line see it whole; from behind the arms show mirrored, as cloth does. A formation of one flies none.

## Why
Nothing in the battle reacts to a banner yet, so keeping it out of the sim keeps the hash and saves blind to looks (D-FDFGV2IO4IVSSSZE). Clients agree on the soldiers, so they nearly always agree on the bearer; a moment's difference after a fall only moves who is drawn with the pole.

## Consequences
Once banners have effects (B-BSRBWJG3QEZKZD6I) the bearer must become sim state, saved and hashed; the look stays render content.
