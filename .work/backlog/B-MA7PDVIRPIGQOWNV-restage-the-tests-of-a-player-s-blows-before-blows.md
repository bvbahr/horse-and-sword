---
created: 2026-12-31
---

# B-MA7PDVIRPIGQOWNV Restage the tests of a player's blows before blows by contact are switched on

## Why
`contact_hits` in `content/battle/melee.json` is off, and U-52SSQNBTD6VKASUS means to switch it on. A trial with it on (the second review of U-7GAW5ALDSWJXF5VK, 2026-12-31) failed three tests of `core/net/room_test.pmr`: two of the tally of a player's blows, which stage the foe for the table, so that a comrade or the foe's own body is in the way, and `test_remote_seat_halted_horse_admit_judge_and_passed_stall`. The tallies agreed with the verdicts in every trial, so it is the staging and not the count that is wrong.

## Done-when
- The tests of `core/net/room_test.pmr` pass with `contact_hits` on, as they do with it off
- It is known why a room resumed from a save ruled the same three strikes Blocked, Blocked, Hit where the room that was not saved ruled Blocked, Hit, Blocked, with contact on: the way the test builds its second room, or something that the save leaves out

## Notes
The branch `campaign-skills` has the tally and its tests; `main` has neither until the campaign goes there. `core/net/contact_blows_test.pmr` has scenes that are staged for contact.
