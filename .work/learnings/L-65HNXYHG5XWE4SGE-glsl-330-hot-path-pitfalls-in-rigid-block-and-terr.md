---
date: 2026-12-20
read_if:
  - you are editing BLOCK_FRAG, GROUND_FRAG, terrain vertex shaders, or optimizing OpenGL frame time
refs:
  - client/shaders.pmr
  - client/render.pmr
  - client/pose.pmr
  - client/terrain.pmr
---

# L-65HNXYHG5XWE4SGE GLSL 330 hot-path pitfalls in rigid-block and terrain rendering

## Observation
Three concrete shader hot-path bottlenecks appeared during profiling on gpc21 (RTX 3080 Ti, 1920x1080, 4x MSAA):
- Evaluating heightfield trig inside GROUND_VERT, BLOCK_VERT, and SHADOW_VERT alongside finite-difference fbm stacks (~104 vnoise calls/pixel) in GROUND_FRAG inflated gfx_bench_1k GPU time from 0.88 / 1.25 ms to 2.11 / 4.31 ms. Precomputing the static 112x112 terrain VBO + normals once on CPU, passing per-instance ground_y on pose::Instance, replacing finite-difference noise with analytical-gradient vnoise_d (~7 calls/pixel), and guarding road/rut/puddle math outside the road corridor cut GPU time back to 0.93 / 1.40 ms (+0.05 / +0.15 ms over flat ground) and cut terrain_showcase 2.5x (1.85 / 2.19 ms to 0.73 / 1.00 ms).
- Skipping texelFetch on distant face fragments (face_vis <= 0.001) recovered 0.35 ms GPU p50 on 107k-block --detail full frames (2.97 to 2.62 ms).
- Gating high-frequency cloth weave with many nested fwidth(phys_uv) branches hurt NVIDIA Ampere occupancy (+0.43 ms GPU on 108k-block full frames); a small number of warp-coherent distance thresholds recovered GPU p99 to 3.90 ms.

## Why it matters
Procedural shaders stay fast on integrated and discrete GPUs alike when static geometry math stays on CPU, ground gradients are analytical rather than finite-differenced, and fragment branches stay coarse and warp-coherent.
