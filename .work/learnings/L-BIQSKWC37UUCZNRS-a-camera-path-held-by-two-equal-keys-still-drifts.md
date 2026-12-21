---
date: 2026-12-21
read_if:
  - you author a scripted camera path that holds a view still
refs:
  - content/render/cameras/pose_sheet.json
---

# L-BIQSKWC37UUCZNRS A camera path held by two equal keys still drifts; a still shot needs four

## Observation
A camera path is a Catmull-Rom spline, so a view held by only two equal keys still drifts toward its neighbours between them (related to L-2PRYT3LOLVGLOTUM). t-blade-edge's first close camera did that and missed its soldier in about one cell in six; four equal keys per view stand still between the middle two.

## Why it matters
Shot sheets that hold each cell with two keys can silently show the wrong framing, and the owner judges looks from them.
