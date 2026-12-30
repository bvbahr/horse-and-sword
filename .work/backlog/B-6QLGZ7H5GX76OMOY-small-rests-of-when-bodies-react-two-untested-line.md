---
created: 2026-12-30
---

# B-6QLGZ7H5GX76OMOY Small rests of when bodies react: two untested lines, a minimised window, a bearer's shoulder

## Why
Left over from the review of when bodies react (`U-J6HJXFI5URRIX3N6`). None is wrong in play today.

## Done-when
- A test fails when `stage::show` does not take in the agents the join left, or when the served battle does not hand them over: today the first-frame flinch of up to 242 bodies could come back unseen
- A minimised window under a real window manager is seen to play nothing when it opens again, or the way it asks `minimised` has a test
- A standard bearer's shoulder blocks do not vanish for a few frames in first person on a low hit

## Notes
- For the first: `before` as a required argument of `Bodies.make`, passed there by the join test, leaves only the argument in `client/main.pmr` unproved.
- When a key to swap weapons comes: `activate_verdict_checked` in `client/react_corr.pmr` looks dead and is not. The player's blow lands, they swap, and the news that it was blocked comes within 9 ticks: only that function then shows the recoil. Give `client/served_test.pmr` that case.
- News of the time since a hit, handed to the bodies with the hit, would let a late reaction start part way instead of from its beginning. Only if a film shows the need.
