---
created: 2026-12-23
---

# B-Q2I65EWLH6BJAZ5Z Refuse a scenario that seats players on both sides

## Why
The game is co-op only (D-56PH74KVVMEHJP6V), but a scenario that seats players on both sides loads: `core/battle/content.pmr#give_commands` checks that one seat's formations share a side, not that all seats do. Such a battle runs with rules nobody made for it, as blows between players are timed by when they land instead of when they were seen. A modder would find out by playing.

## Done-when
- The loader refuses a scenario whose seats command formations of different sides, and names both seats

## Notes
Found in the review of the host's half of s-four-aims.
