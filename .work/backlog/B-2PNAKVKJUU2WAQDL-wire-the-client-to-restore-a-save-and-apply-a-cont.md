---
created: 2026-12-19
---

# B-2PNAKVKJUU2WAQDL Wire the client to restore a save and apply a content reload

## Why
The fast dev loop exists only for the headless sim; the developer looking at a battle in the client does not get it yet.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
The dev loop's program (dev/battle) has no window. When the client has a battle to show (s-battle-render), it should restore a save and apply a reload as the dev program does.
