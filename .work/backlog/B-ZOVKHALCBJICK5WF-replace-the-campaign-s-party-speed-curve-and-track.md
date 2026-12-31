---
created: 2026-12-31
---

# B-ZOVKHALCBJICK5WF Replace the campaign's party speed curve and track tiers by our own

## Why
The curve that makes large parties slower, `(200 / (200 + men))^0.4` in `core/campaign_world/party_speed.pmr`, was taken from Bannerlord by an earlier worker, and the tiers by which a track is read follow that game's. The project's rule is never to copy another game's content. The owner did choose that style for the map and its controls (sheet campaign-spike/bannerlord-map-redesign on the shelf), which is another matter.

## Done-when
- The speed of a party by its size follows a curve of our own, set in the content
- What a track tells at which skill is our own, set in the content

## Notes
How much slower a large party ought to be is the owner's (balance).
