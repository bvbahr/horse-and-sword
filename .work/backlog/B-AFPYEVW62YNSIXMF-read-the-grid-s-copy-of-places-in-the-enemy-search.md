---
created: 2026-12-27
---

# B-AFPYEVW62YNSIXMF Read the grid's copy of places in the enemy searches too

## Why
- best_enemy_in and unshoved walk the grid the way the overlap push did, reading places, sides and kinds by agent index. After task/grid-holds-places they are the next largest walks in steer.
- nearest_enemy_in is also called between ticks by face_at_foe, for scripted players, when the grid's copy of the places is stale. It would need a path of its own.

## Done-when
- the walks inside steer read the grid's copy, and the digests are unchanged
- the gate shows what it saved

## Notes
From task/grid-holds-places (U-U7WIANQZXTZVJ2PO).
