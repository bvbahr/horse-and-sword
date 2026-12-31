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
- 2026-12-30, measured in render_gate_crush at 1920x1080 (graphics-cost/report.md on the shelf): blood that lies takes 5 ms at the median, 15 ms where most men lie dead and the camera is among them, and 35 ms at most, on rob1's Radeon and Intel HD 530 alike; 0.2 and 1.0 ms on the RTX 3080 Ti. So it is the pixels it covers near by that cost, not only the far rings.
