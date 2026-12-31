---
date: 2026-12-31
read_if:
  - you place parties or change people by hand in a test and then compare the world with one that was saved and loaded
  - a resumed world goes on differently from the one it was saved from
refs:
  - core/campaign_world/indexes.pmr#rebuild_derived_caches
  - core/campaign_save/campaign_save_test.pmr#test_a_band_teaches_once_a_day_through_a_save
---

# L-3CDQL4MYHLIATCGG A test that puts a party somewhere by hand has to renew the caches before it saves

## Observation
Loading a save works the caches out anew from where the parties are. A world in which a test moved a party without the functions of the game goes on with the old ones, so the two part, and the digests differ only when something asks a stale cache: here a day of the game later.

## Why it matters
It reads as a fault of the save, which is right. Call `rebuild_derived_caches` after placing anything by hand. What the running game keeps up itself is a different matter: L-O4NIMUVQSWNII557.
