---
date: 2026-12-21
read_if:
  - you are extending client/pose.pmr posing loops, adding procedural idle or animation families, or adding per-vertex wind/animation shaders
refs:
  - client/pose.pmr
  - client/idle.pmr
  - client/render.pmr
  - client/shaders.pmr
---

# L-Q6YLI5KWYQJF77DR Outline per-family idle joint builders and precompute shader wind uniforms to keep pose() stack compact and GPU wind overhead near zero

## Observation
Inlining humanoid, equine, and camp-cloth idle joint-chain math directly inside pose() grew the compiled p_pose_pose function from 17.9 KB (8.0 KB stack frame) on main to 25.9 KB (15.3 KB stack frame) and slowed 5,000-agent render_bench --detail full from ~122 fps p50 even when idle was gated. Outlining apply_human_idle, apply_horse_idle, and apply_cloth_idle into helper functions, hoisting the idle_frames scratch array outside the per-body loop with a u32 idle_mask bitmask, splitting a branch-free plain-part hot loop for non-fighting/non-idle parts, and gating sample_wind_gust on non-zero wind weights shrank p_pose_pose back to 17.9 KB / 8.0 KB stack and lifted render_bench p50/p99 from 727 / 199 fps to 939 / 226 fps (and --detail full from 122 / 98 fps to 153 / 101 fps). On the GPU side, computing normalized wind direction and gust-sharpness shaping once per frame on CPU uniforms instead of calling length() and pow() per vertex in SHADOW_VERT and BLOCK_VERT reduced the 5,000-agent gfx_bench_5k wind overhead to ~0.00 ms (2.28 / 3.69 ms vs 2.35 / 3.67 ms with wind off). The reactions to blows met the same again: a 352-byte struct set to nothing for each body on the stack of pose_standing cost every agent that was not reacting, and went away once it lived in the per-frame Limbs scratch and was filled only by an outlined helper.

## Why it matters
The per-agent CPU posing loop and instanced vertex shaders sit on the critical frame path for 5,000+ agents. Keeping cold or family-specific procedural pose builders outlined with compact stack frames preserves I-cache residency for the common plain-part placement path, and lifting frame-invariant trig/normalization/power work out of vertex shaders onto CPU uniforms avoids paying per-vertex register pressure across hundreds of thousands of block corners.
