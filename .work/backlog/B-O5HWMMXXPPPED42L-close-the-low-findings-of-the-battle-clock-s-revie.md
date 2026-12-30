---
created: 2026-12-30
---

# B-O5HWMMXXPPPED42L Close the low findings of the battle clock's review

## Why
The review of the battle clock (U-L57OCJLLB6FQK22P) broke the code in ways no test noticed, and found names that mislead. The code is right in each place today.

## Done-when
- a test fails when the observer's N keeps the old seed, when pause is ignored in `Watching.frame`, and when the camera there or a client's camera (`main.pmr`) goes by the run's clock
- `Asks.start_over` in `client/observer.pmr` is named as the question it is, and the comment on `Bodies.take_in` does not claim what `stage::show` decides
- `scene_s` in `client/served.pmr`, the seconds since the join, no longer shares its name with `stage::Now.scene_s`
- `client/stub.pmr` says that a formation falls at a moment of the scene, not of the run

## Notes
What only the frame loop decides (that it calls `take_in`, which clock the renderer gets) needs a window to test. `client/stub.pmr` now imports `client/stage.pmr` for `Fed`, so `client/scenario.pmr` pulls in the frame loop: weigh moving `Fed` when either is next touched.
