---
created: 2026-12-31
---

# B-YAHPUTNEQBSVZ5FL An order across the big map can end in Blocked although there is a way

## Why
A search for a way over open land stops at 16,384 cells (`MAX_NAV_EXPANSIONS`). What it has by then is `Partial`, which `nav_plan_party_path` drops, and planning again can end in `Blocked` although there is a way. It never happened in ten days at 1,000 settlements and 5,000 parties, but the big map has 55,696 cells, so a player's order across it could meet this. A way by road of more than 256 roads cannot be walked either.

## Done-when
- An order from one corner of the big map to the other finds the way there is, by land and by road, each with a test

## Notes
With the cap raised to the number of cells, `Partial` would go altogether.
