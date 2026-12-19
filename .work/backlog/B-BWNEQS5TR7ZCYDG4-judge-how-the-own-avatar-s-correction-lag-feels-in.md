---
needs: owner
created: 2026-12-19
---

# B-BWNEQS5TR7ZCYDG4 Judge how the own avatar's correction lag feels in a crowd

## Why
The prediction of the own avatar missed the host by 0.25 m at p99 (0.36 m worst) in both netcode models, because bodies the client cannot know about push the avatar in a crowd. The correction keeps running: an error stood on screen 267 ms at the median, 3.5 s at p99 and 5.6 s worst, though no frame corrected more than 0.158 m and nothing snapped. Whether that reads as a lag or as a soft push is a matter of feel, which the numbers cannot judge. The lever, if it feels wrong, is a bigger client-side separation model.

## Done-when
- The owner has played a crowded battle with the shipped settings and called the correction acceptable, or named what to change

## Notes
TODO
