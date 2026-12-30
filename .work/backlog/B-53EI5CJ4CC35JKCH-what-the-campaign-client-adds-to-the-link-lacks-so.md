---
created: 2026-12-30
---

# B-53EI5CJ4CC35JKCH What the campaign client adds to the link lacks some tests

## Why
Found by breaking the code on purpose in the reviews of U-KP5QYBLBPWI2HXXB.

- No test fails when a BattleReady lost on the way is not sent again (`campaign_client/battle_mode.pmr`), when the map of another's host stops playing on between two samples, or when votes for the fast clock outlive a battle.
- In `test_battle_waits_for_a_player_who_is_slow_to_load` the words "both must still be there" cannot fail: they are asked long before any time-out.
- `client.part_came_s` and `host_incarnation_epoch` are read by tests only.
- After a frame longer than 0.1 s the camera that follows needs a moment to catch up with the map of another's host.
- `picture_test.pmr` covers 1920x1080 only.
- `mise run run:campaign-smoke` is not part of `mise run check`, and no test opens a window, so a client that does not start goes unseen until somebody runs it.
- An answer that comes while there is trouble with the link is shown for one frame only (`campaign_client/battle_mode.pmr`, `pump`).

## Done-when
- Each break named here makes a test fail, and fields that only tests read are gone
- A client that does not start fails the check

## Notes
TODO
- Escape pressed while a game played alone stands still for 15 s or more in a battle may quit it: the client takes its own host for lost.
- A battle that lost its host says "Escape: close the game", but the first Escape leads back to the campaign map and only the second closes the game.
