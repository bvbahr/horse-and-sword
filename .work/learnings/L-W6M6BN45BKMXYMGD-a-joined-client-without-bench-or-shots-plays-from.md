---
date: 2026-12-20
read_if:
  - you script a multi-seat run or shots with several clients
refs:
  - client/main.pmr
---

# L-W6M6BN45BKMXYMGD A joined client without --bench or --shots plays from the keyboard and ignores its scenario's script

## Observation
In s-banners-avatars' four-seat shots, joined clients started without --bench or --shots took their input from the keyboard and never ran the scenario's scripted moves, so the walkers stood still.

## Why it matters
A scripted multi-seat shot or test needs --bench on every scripted client, or it silently shows nothing moving.
