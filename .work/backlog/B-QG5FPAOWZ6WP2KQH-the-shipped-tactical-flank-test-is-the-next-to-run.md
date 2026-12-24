---
created: 2026-12-24
---

# B-QG5FPAOWZ6WP2KQH The shipped tactical flank test is the next to run into its time limit

## Why
`test_shipped_tactical_flank_launches_double_envelopment_and_screens` (core/battle/ai_test.pmr) is now the longest test of the commit hook: 4.67 s of its 10 s limit at a load under 38, and more on a busier host. It plays 65 s of a shipped scenario to show how that scenario goes, so it cannot simply be cut. Next come the two on players without a soldier in core/net/room_test.pmr and the adaptive review in core/save/host_test.pmr, at 3 to 3.5 s.

## Done-when
- No test of the hook needs more than half its limit at a load of 50 on gpc21, or the one that does is no longer in the hook

## Notes
Worth doing once one of them times out, or when the battle's tick gets dearer. From U-4OKDUWL7KMKKLTMH.
- 2026-12-24: it ran into the 10 s limit in a check on main at a load of about 30, with a save run and a bench beside it, and passed the next time. So it is due.
