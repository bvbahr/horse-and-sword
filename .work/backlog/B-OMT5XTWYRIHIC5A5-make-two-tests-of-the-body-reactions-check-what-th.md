---
created: 2026-12-30
---

# B-OMT5XTWYRIHIC5A5 Make two tests of the body reactions check what they promise

## Why
The verification of the body reactions (U-J6HJXFI5URRIX3N6) found two tests that promise more than they check. The code is right today; a slip there would show only on screen.

## Done-when
- the test of a two-handed blend in `client/pose_test.pmr` compares two different idles, not the full idle twice
- the first-person proof in `client/pose_test.pmr` covers every case its name and comment promise, or they say what it covers

## Notes
The findings with their lines: the shelf's `m2-drive-handoff/U-J6HJXFI5URRIX3N6-astra-verify1.md`. The tests are on the branch `reaction-schema-and-pose` until it lands.
