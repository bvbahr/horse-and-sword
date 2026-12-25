---
status: accepted
date: 2026-12-20
read_if:
  - you change what banner a formation flies, or how its cloth hangs
refs:
  - content/render/banners.json
  - client/banners.pmr
---

# D-S472IJSU3DWRUARW The look of a formation's standard is render content: a crossbar cloth facing the formation's way

## Context
s-banners-avatars gives each formation a standard so players tell formations apart by look. The first cut put the banner's name in battle content; review found that ties a look to the content digest, so a re-coloured banner would break joins and saves.

## Decision
Which banner a formation of two or more flies is render content, mapped by battle and formation in banners.json. The cloth hangs from a crossbar facing the formation's way, so the cameras behind a line see it whole; from behind the arms show mirrored, as cloth does. A formation of one flies none.

## Why
Nothing in the battle reacts to how a banner looks, so keeping it out of the sim keeps the hash and saves blind to looks (D-FDFGV2IO4IVSSSZE).

## Consequences
Who carries the standard is part of the battle since 2026-12-25 (D-AWH367FRIRYNDNY5); until then each client picked him. What an effect of the banner needs (B-BSRBWJG3QEZKZD6I) reads the bearer, never the look.
