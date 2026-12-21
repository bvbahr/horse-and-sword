---
created: 2026-12-21
---

# B-2EKTZSTC62T75EG6 Hold each pose-sheet camera cell with four equal keys

## Why
content/render/cameras/pose_sheet.json holds each cell with two keys, so the spline drifts between them and a cell may miss its soldier (t-blade-edge saw this in a camera of its own in one cell in six). The owner judges poses from this sheet.

## Done-when
- The pose sheet's shots are checked for cells that miss their soldier
- Every cell is held by four equal keys and every shot shows its soldier

## Notes
TODO
