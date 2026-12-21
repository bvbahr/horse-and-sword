---
created: 2026-12-22
---

# B-FPU4Q7PRY24WBRDJ Draw no blood on the ground that is too far away to see

## Why
`until_m` in content/render/blood.json applies only when blood is laid. The full rings of splats and pools go through the vertex shader every frame wherever the camera is. The cost has a fixed ceiling, and nobody has measured it on turd1's Iris Xe, where the ring sizes may need to be smaller.

## Done-when
- the blood passes' GPU time is measured on turd1 with full rings, near and far
- blood past its distance costs nothing worth measuring, or the measurement shows it does not matter

## Notes
- From t-blood: also tune the ring sizes for the Iris Xe in the crush.
