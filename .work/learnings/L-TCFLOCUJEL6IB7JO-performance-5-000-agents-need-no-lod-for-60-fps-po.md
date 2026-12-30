---
date: 2026-12-19
read_if:
  - you judge pomar's performance dimension
  - you change the renderer's posing, LOD or instance upload
refs:
  - client/pose.pmr
  - client/render.pmr
  - content/render/render.json
---

# L-TCFLOCUJEL6IB7JO Performance: 5,000 agents need no LOD for 60 fps; posing is 44 ns a block on one core and the instance upload 0.13 ms

## Observation
Language: posing in a `--release` build, which keeps overflow checks, costs about 44 ns a block on one core (38,000 blocks in 1.66 ms), so the CPU needs no LOD at 5,000 agents. Our design: orphaning and refilling the instance buffer each frame costs 0.13 ms for 38,000 blocks of 52 bytes, so persistent mapping is not needed at this scale. Frame p99 on gpc21 is 0.95 ms with the tiers and 2.19 ms with every agent at full detail, both far inside 60 fps; the tiers cut pose 4.4x and GPU 2.8x (U-KZ2BU6NYPVNDI2LD's Evidence, provisional: a shared host).

## Why it matters
Headroom is large, so detail (more blocks) is cheaper to buy than LOD; revisit when the sim's load shares the host.

It did not last. On 2026-12-30, with a man of some four times the blocks, equipment, poses and idling, every agent at full detail took 13.4 ms at p50 and 17.6 ms at p99 on the processor of the frame gate (rob1, some 145,000 blocks, pose alone 10.3 and 14.1 ms), over the 16.67 ms of 60 fps. The tiers are needed now.
