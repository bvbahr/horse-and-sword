---
created: 2026-12-19
---

# B-UUU3HRDQBUKKLO6R Cull agents outside the view and measure it with the sim's load on the same host

## Why
Nothing is culled: every agent is posed and drawn each frame. The 17x frame margin holds without the sim; s-render-gate adds the sim's load on the same host.

## Done-when
- The render gate's frame figures with the real sim on one host say whether culling is needed, and it is added only if so

## Notes
TODO
