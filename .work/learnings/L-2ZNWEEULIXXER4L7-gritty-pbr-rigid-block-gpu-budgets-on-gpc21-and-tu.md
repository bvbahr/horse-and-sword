---
date: 2026-12-20
read_if:
  - you are changing LOD tier distances, shader detail cutoffs, MSAA, or judging gritty_lowfi GPU headroom on gpc21 or turd1
refs:
  - content/render/render.json
  - dev/bench-gfx.sh
  - client/shaders.pmr
---

# L-2ZNWEEULIXXER4L7 Gritty PBR rigid-block GPU budgets on gpc21 and turd1 (with +25% LOD)

## Observation
On gpc21 (RTX 3080 Ti, 1920x1080, 4x MSAA), the full 16-surface gritty_lowfi stack with 2048-square 9-tap PCF shadows, procedural faces, cloth/banners, and rolling terrain runs at 0.93 / 1.40 ms GPU p50/p99 on gfx_bench_1k (1,000 agents, up to 21,511 blocks), 0.73 / 1.00 ms GPU on terrain_showcase, and 2.05 / 2.92 ms GPU on gfx_bench_5k tiered (5,000 agents, up to 66,311 blocks; 2.88 / 3.75 ms even at 111,536 full-tier blocks pre-terrain). On real turd1 hardware (Intel Iris Xe TGL GT2, 1916x1041, Mesa 25.0.7, pre-terrain commit f44c248), extending LOD cutoffs by +25% (60/160 m to 75/200 m + 25% shader detail distance) increased full-tier agents by +44% yet added only +1.44 / +1.48 ms GPU (10.81 / 15.70 ms, 89 / 63 fps on gfx_bench_1k; 98 / 66 fps on live-sim crush_1k; 76 / 60 fps even with all 1,000 agents in full tier).

## Why it matters
The full gritty PBR rigid-block visual target clears the 5,000-agent 60 fps bar on gpc21 with >4x GPU headroom and meets the 1,000-agent 60 fps p50 / >30 fps p99 bar on turd1 even at the extended 75/200 m LOD default.
